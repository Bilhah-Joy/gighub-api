

A backend API built with FastAPI for GigHub, a Nairobi-based freelancing 
platform that connects freelancers with clients needing short-term work.

Admission Number: C027-01-0920/2024


- List all gigs, with optional filtering by category and budget range
- View a single gig by ID
- Search gigs by title
- Create a new gig listing
- Update a gig's budget or status
- Delete a gig listing


- FastAPI
- Pydantic (data validation)
- Docker


pip install -r requirements.txt
uvicorn main:app --reload


Visit `http://127.0.0.1:8000/docs` for the interactive Swagger documentation.


docker build -t gighub-api .
docker run -d -p 8000:8000 --name gighub-container gighub-api:latest

#swagger UI Screenshots

![Swagger UI Overview](screenshot-swagger-overview.png)

![GEt gigs](screenshot-get-gigs.png)

![GET gig by id](screenshot-get-gig-by-id.png)

![Search](screenshot-search.png)

![POST](screenshot-post.png)

![PUT](screenshot-put.png)

![DELETE](screenshot-delete.png)
