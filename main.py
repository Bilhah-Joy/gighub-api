from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(
    title="GigHub API - C027-01-0920/2024",
    description="An API for managing freelance gig listings on GigHub, a Nairobi-based freelancing platform",
    version="1.0.0"
)

gigs_db = [
    {"id": 1, "title": "Fix Checkout Bugs on a Shopify Store", "description": "Our Shopify store keeps failing at the payment step. Need someone to diagnose and fix the checkout bugs within a week.", "category": "Development", "budget": 17500.0, "currency": "KES", "status": "Open", "client_name": "Bilhah JOY"},
    {"id": 2, "title": "Eye-Catching Packaging for a Honey Brand", "description": "We are launching a raw honey product line and need shelf-ready packaging design that stands out in supermarkets.", "category": "Design", "budget": 8500.0, "currency": "KES", "status": "Closed", "client_name": "Patience Wonder"},
    {"id": 3, "title": "Proofread a 120-Page Self-Help Manuscript", "description": "We have a 120-page self-help manuscript that needs professional proofreading and light editing before self-publishing.", "category": "Writing", "budget": 13000.0, "currency": "KES", "status": "In Progress", "client_name": "Purity Hadassah"},
    {"id": 4, "title": "Integrate M-Pesa Payments into a Booking App", "description": "Our salon booking platform needs M-Pesa STK push integration so clients can pay for appointments directly in the app.", "category": "Development", "budget": 21000.0, "currency": "KES", "status": "Open", "client_name": "Maven Gracious"},
    {"id": 5, "title": "Weekly Blog Articles for a Travel Agency", "description": "Looking for a writer to produce 4 blog articles per month covering Kenyan travel destinations for our agency website.", "category": "Writing", "budget": 11000.0, "currency": "KES", "status": "Open", "client_name": "Dylan David"},
]

ALLOWED_CATEGORIES = ["Development", "Design", "Writing"]
ALLOWED_STATUSES = ["Open", "In progress", "Closed"]


class GigCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=20, max_length=500)
    category: str = Field(description="Must be one of: Development, Design, Writing")
    budget: float = Field(gt=0)
    client_name: str = Field(min_length=2, max_length=50)


class GigUpdate(BaseModel):
    budget: Optional[float] = Field(None, gt=0)
    status: Optional[str] = Field(None, description="Must be one of: Open, In Progress, Closed")



@app.get("/gigs")
def get_gigs(category: Optional[str] = None, min_budget: Optional[float] = None, max_budget: Optional[float] = None):
    
    results = gigs_db

 
    if category:
        results = [gig for gig in results if gig["category"].lower() == category.lower()]

    if min_budget is not None:
        results = [gig for gig in results if gig["budget"] >= min_budget]

    if max_budget is not None:
        results = [gig for gig in results if gig["budget"] <= max_budget]

        return results 

 
@app.get("/gigs/search")
def search_gigs(q: str):
   
    results = []
    for gig in gigs_db:
        if q.lower() in gig["title"].lower():
            results.append(gig)
    return results


@app.get("/gigs/{gig_id}")
def get_gig(gig_id: int):
    
    for gig in gigs_db:
        if gig["id"] == gig_id:
            return gig
    raise HTTPException(status_code=404, detail="Gig not found")



@app.post("/gigs")
def add_gig(gig: GigCreate):

    if gig.category not in ALLOWED_CATEGORIES:
        raise HTTPException(status_code=400, detail=f"Category must be one of: {ALLOWED_CATEGORIES}")

    new_id = max([g["id"] for g in gigs_db]) + 1 if gigs_db else 1

    new_gig = {
        "id": new_id,
        "title": gig.title,
        "description": gig.description,
        "category": gig.category,
        "budget": gig.budget,
        "currency": "KES",
        "status": "Open",
        "client_name": gig.client_name
    }

    gigs_db.append(new_gig)

    return {"message": "Gig created successfully", "gig": new_gig}



@app.put("/gigs/{gig_id}")
def update_gig(gig_id: int, gig_update: GigUpdate):
   
    if gig_update.status is not None and gig_update.status not in ALLOWED_STATUSES:
        raise HTTPException(status_code=400, detail=f"Status must be one of: {ALLOWED_STATUSES}")

    for index, gig in enumerate(gigs_db):
        if gig["id"] == gig_id:
            if gig_update.budget is not None:
                gigs_db[index]["budget"] = gig_update.budget
            if gig_update.status is not None:
                gigs_db[index]["status"] = gig_update.status

            return {"message": "Gig updated successfully", "gig": gigs_db[index]}

    raise HTTPException(status_code=404, detail="Gig not found")



@app.delete("/gigs/{gig_id}")
def delete_gig(gig_id: int):
    """
    Delete a gig listing.
    """
    for index, gig in enumerate(gigs_db):
        if gig["id"] == gig_id:
            deleted_gig = gigs_db.pop(index)
            return {"message": "Gig deleted successfully", "gig": deleted_gig}

    raise HTTPException(status_code=404, detail="Gig not found")


