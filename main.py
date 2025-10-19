from fastapi import FastAPI
from datetime import date
from utils.dbconn import get_db_connection
from auth.auth_functions import verify_token
from pydantic import BaseModel

import uvicorn

# Request models
class TokenVerify(BaseModel):
    idToken: str

#create backend server
app = FastAPI()

@app.post("/v1/new-post")
def create_new_post():
    """Create a new post with dummy data"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insert dummy data into posts table
        insert_query = """
        INSERT INTO posts (user_id, store_id, rating, title, body, visited_at, visibility)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id, created_at;
        """
        
        dummy_data = (
            1,  # user_id (dummy)
            1,  # store_id (dummy - assumes store with id=1 exists)
            4,  # rating (1-5)
            "Great thrift store find!",  # title
            "Found some amazing vintage pieces here. The staff was super helpful and the prices were reasonable.",  # body
            date.today(),  # visited_at
            "public"  # visibility
        )
        
        cursor.execute(insert_query, dummy_data)
        result = cursor.fetchone()
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return {
            "message": "Post created successfully!",
            "post_id": result[0],
            "created_at": result[1]
        }
        
    except Exception as e:
        return {"error": f"Failed to create post: {str(e)}"}

@app.post("/v1/verify-token")
def verify_token_endpoint(token_data: TokenVerify):
    """Verify Firebase ID token and return user info"""
    try:
        user_info = verify_token(token_data.idToken)
        return {
            "message": "Token verified successfully!",
            "user_id": user_info["user_id"],
            "email": user_info["email"]
        }
    except Exception as e:
        return {"error": f"Failed to verify token: {str(e)}"}


#run the server
if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)