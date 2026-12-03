from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from contextlib import asynccontextmanager
from .database import Base, engine, get_db, SessionLocal
from . import models, schemas
from .seed import seed
from .config import settings
from datetime import datetime, timezone

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db: seed(db)
    yield

app = FastAPI(title="Nexus AI CRM API", version="1.0.0", description="AI-assisted customer relationship management API", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(",")], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health(): return {"status":"ok","service":"nexus-api"}
@app.get("/api/dashboard")
def dashboard(db: Session=Depends(get_db)):
    customers=db.query(models.Customer).count(); leads=db.query(models.Lead).count(); deals=db.query(models.Deal).all(); orders=db.query(models.Order).all()
    revenue=sum(o.total for o in orders if o.status != "Refunded")
    pipeline=sum(d.value for d in deals if d.stage != "Won")
    return {"customers":customers,"leads":leads,"revenue":revenue,"pipeline":pipeline,"conversion":round((len([d for d in deals if d.stage=="Won"])/max(len(deals),1))*100,1),"orders":len(orders),"revenue_series":[{"month":m,"revenue":v} for m,v in zip(["Jul","Aug","Sep","Oct","Nov","Dec"],[18400,22100,19800,27600,31200,36480])],"funnel":[{"stage":"New","count":42},{"stage":"Contacted","count":31},{"stage":"Qualified","count":24},{"stage":"Proposal","count":16},{"stage":"Won","count":9}]}
@app.get("/api/customers", response_model=list[schemas.CustomerOut])
def customers(q: str="", db: Session=Depends(get_db)):
    query=db.query(models.Customer)
    if q: query=query.filter((models.Customer.name.ilike(f"%{q}%"))|(models.Customer.company.ilike(f"%{q}%"))|(models.Customer.email.ilike(f"%{q}%")))
    return query.order_by(models.Customer.id).all()
@app.post("/api/customers", response_model=schemas.CustomerOut, status_code=201)
def create_customer(data: schemas.CustomerIn, db: Session=Depends(get_db)):
    if db.query(models.Customer).filter_by(email=data.email).first(): raise HTTPException(409,"A customer with this email already exists")
    obj=models.Customer(**data.model_dump()); db.add(obj); db.commit(); db.refresh(obj); db.add(models.Activity(title="New customer created",detail=f"{obj.name} · {obj.company}",kind="Customer")); db.commit(); return obj
@app.patch("/api/customers/{item_id}", response_model=schemas.CustomerOut)
def update_customer(item_id:int,data:dict,db:Session=Depends(get_db)):
    obj=db.get(models.Customer,item_id)
    if not obj: raise HTTPException(404,"Customer not found")
    for k,v in data.items():
        if k in {"name","email","company","phone","status","segment","source"}: setattr(obj,k,v)
    db.commit(); db.refresh(obj); return obj
@app.delete("/api/customers/{item_id}")
def delete_customer(item_id:int,db:Session=Depends(get_db)):
    obj=db.get(models.Customer,item_id)
    if not obj: raise HTTPException(404,"Customer not found")
    db.delete(obj); db.commit(); return {"deleted":True}
@app.get("/api/leads",response_model=list[schemas.LeadOut])
def leads(db:Session=Depends(get_db)): return db.query(models.Lead).order_by(models.Lead.score.desc()).all()
@app.post("/api/leads",response_model=schemas.LeadOut,status_code=201)
def create_lead(data:schemas.LeadIn,db:Session=Depends(get_db)):
    obj=models.Lead(**data.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@app.patch("/api/leads/{item_id}",response_model=schemas.LeadOut)
def update_lead(item_id:int,data:dict,db:Session=Depends(get_db)):
    obj=db.get(models.Lead,item_id)
    if not obj: raise HTTPException(404,"Lead not found")
    for k,v in data.items():
        if k in {"name","email","company","source","stage","score","value","owner"}: setattr(obj,k,v)
    db.commit(); db.refresh(obj); return obj
@app.get("/api/deals",response_model=list[schemas.DealOut])
def deals(db:Session=Depends(get_db)): return db.query(models.Deal).all()
@app.post("/api/deals",response_model=schemas.DealOut,status_code=201)
def create_deal(data:schemas.DealIn,db:Session=Depends(get_db)):
    obj=models.Deal(**data.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@app.patch("/api/deals/{item_id}",response_model=schemas.DealOut)
def update_deal(item_id:int,data:dict,db:Session=Depends(get_db)):
    obj=db.get(models.Deal,item_id)
    if not obj: raise HTTPException(404,"Deal not found")
    for k,v in data.items():
        if k in {"title","company","value","stage","probability","owner","expected_close"}: setattr(obj,k,v)
    db.commit(); db.refresh(obj); return obj
@app.get("/api/orders")
def orders(db:Session=Depends(get_db)):
    return [{"id":o.id,"number":o.order_number,"customer":o.customer.name,"company":o.customer.company,"total":o.total,"status":o.status,"channel":o.channel,"date":o.created_at.isoformat()} for o in db.query(models.Order).options(joinedload(models.Order.customer)).order_by(models.Order.id.desc()).all()]
@app.get("/api/activities")
def activities(db:Session=Depends(get_db)):
    return [{"id":a.id,"title":a.title,"detail":a.detail,"kind":a.kind,"actor":a.actor,"created_at":a.created_at.isoformat()} for a in db.query(models.Activity).order_by(models.Activity.id.desc()).limit(12).all()]
@app.get("/api/tasks",response_model=list[schemas.TaskOut])
def tasks(db:Session=Depends(get_db)): return db.query(models.Task).order_by(models.Task.due_date).all()
@app.post("/api/tasks",response_model=schemas.TaskOut,status_code=201)
def create_task(data:schemas.TaskIn,db:Session=Depends(get_db)):
    obj=models.Task(**data.model_dump()); db.add(obj); db.commit(); db.refresh(obj); return obj
@app.patch("/api/tasks/{item_id}",response_model=schemas.TaskOut)
def update_task(item_id:int,data:dict,db:Session=Depends(get_db)):
    obj=db.get(models.Task,item_id)
    if not obj: raise HTTPException(404,"Task not found")
    obj.completed=bool(data.get("completed",obj.completed)); db.commit(); db.refresh(obj); return obj
@app.post("/api/ai/chat")
def ai_chat(data:schemas.ChatIn,db:Session=Depends(get_db)):
    from .ai import answer
    context={"customers":db.query(models.Customer).count(),"leads":db.query(models.Lead).count(),"pipeline":sum(d.value for d in db.query(models.Deal).all()),"orders":db.query(models.Order).count(),"at_risk":[c.name for c in db.query(models.Customer).filter(models.Customer.status=="At risk").limit(5).all()]}
    return {"answer":answer(data.message,context),"mode":"claude" if settings.anthropic_api_key else "demo"}
@app.post("/api/ai/insights")
def ai_insights(db:Session=Depends(get_db)):
    from .ai import answer
    context={"customers":db.query(models.Customer).count(),"leads":db.query(models.Lead).count(),"pipeline":sum(d.value for d in db.query(models.Deal).all()),"at_risk":[c.name for c in db.query(models.Customer).filter(models.Customer.status=="At risk").all()]}
    return {"insights":answer("Create three concise, actionable CRM insights from this data.",context),"mode":"claude" if settings.anthropic_api_key else "demo"}
