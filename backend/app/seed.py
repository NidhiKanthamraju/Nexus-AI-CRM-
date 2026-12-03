from sqlalchemy.orm import Session
from .models import Customer, Lead, Deal, Order, Activity, Task

CUSTOMERS = [
 ("Olivia Rhye","olivia@acme.io","Acme Studio","+1 415 555 0101","Active","Enterprise",12480,18,"Referral"),
 ("Phoenix Baker","phoenix@northstar.co","Northstar Labs","+1 415 555 0102","Active","Growth",8640,12,"Website"),
 ("Lana Steiner","lana@orbit.com","Orbit Design","+1 415 555 0103","At risk","Growth",4320,7,"LinkedIn"),
 ("Demi Wilkinson","demi@layers.dev","Layers","+1 415 555 0104","Active","Enterprise",15320,24,"Referral"),
 ("Candice Wu","candice@catalog.io","Catalog","+1 415 555 0105","Active","SMB",2180,4,"WooCommerce"),
 ("Natali Craig","natali@circooles.com","Circooles","+1 415 555 0106","Inactive","SMB",980,2,"Website"),
 ("Drew Cano","drew@ command.com","Command+R","+1 415 555 0107","Active","Growth",6240,9,"Campaign"),
 ("Orlando Diggs","orlando@quotient.io","Quotient","+1 415 555 0108","Active","Enterprise",18900,31,"Referral"),
]

def seed(db: Session):
    if db.query(Customer).count(): return
    customers=[]
    for row in CUSTOMERS:
        c=Customer(name=row[0],email=row[1].replace(" ",""),company=row[2],phone=row[3],status=row[4],segment=row[5],lifetime_value=row[6],orders_count=row[7],source=row[8]); db.add(c); customers.append(c)
    db.flush()
    for i,c in enumerate(customers): db.add(Order(order_number=f"NX-{1048+i}",customer_id=c.id,total=[1240,860,420,1530,218,98,624,1890][i],status=["Delivered","Processing","Delivered","Delivered","Shipped","Refunded","Processing","Delivered"][i]))
    leads=[("Eleanor Pena","eleanor@stride.io","Stride AI","LinkedIn","Qualified",88,14500),("Robert Fox","robert@vertex.com","Vertex Group","Website","New",54,8200),("Jane Cooper","jane@figma.com","Figma","Referral","Proposal",94,22000),("Cody Fisher","cody@layers.com","Layers","Campaign","Contacted",67,6800)]
    for x in leads: db.add(Lead(name=x[0],email=x[1],company=x[2],source=x[3],stage=x[4],score=x[5],value=x[6]))
    deals=[("Enterprise platform rollout","Acme Studio",24000,"Proposal",80),("Annual growth plan","Northstar Labs",12800,"Negotiation",70),("Commerce redesign","Orbit Design",8600,"Discovery",35),("Customer data platform","Quotient",32000,"Won",100),("Team expansion","Layers",5400,"Qualified",50)]
    for x in deals: db.add(Deal(title=x[0],company=x[1],value=x[2],stage=x[3],probability=x[4]))
    tasks=[("Follow up with Jane Cooper","2026-12-04","High"),("Review Acme renewal proposal","2026-12-05","High"),("Send onboarding resources to Phoenix","2026-12-06","Medium"),("Prepare November performance report","2026-12-08","Low")]
    for x in tasks: db.add(Task(title=x[0],due_date=x[1],priority=x[2]))
    for x in [("New enterprise customer added","Olivia Rhye joined from Acme Studio","Customer"),("Deal moved to negotiation","Northstar Labs · Annual growth plan","Deal"),("Order delivered","NX-1051 · $1,530","Order"),("AI identified a retention opportunity","Lana Steiner may need a proactive check-in","AI")]: db.add(Activity(title=x[0],detail=x[1],kind=x[2]))
    db.commit()
