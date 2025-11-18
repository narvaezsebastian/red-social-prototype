from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

load_dotenv()

app = FastAPI(title="Red Social API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Supabase configuration
try:
    supabase: Client = create_client(
        os.getenv("SUPABASE_URL"),
        os.getenv("SUPABASE_KEY")
    )
    print("✅ Conexión a Supabase establecida")
except Exception as e:
    print(f"❌ Error conectando a Supabase: {e}")
    supabase = None

# Models
class PostCreate(BaseModel):
    content: str
    image_url: Optional[str] = None

class Post(BaseModel):
    id: str
    user_id: str
    content: str
    image_url: Optional[str] = None
    created_at: str
    username: str
    full_name: str
    avatar_url: Optional[str] = None
    likes_count: int = 0
    user_has_liked: bool = False

# Routes
@app.get("/")
async def root():
    return {"message": "Red Social API - Bienvenido"}

@app.get("/health")
async def health_check():
    if supabase:
        try:
            # Test connection
            result = supabase.table('posts').select('id', count='exact').limit(1).execute()
            return {"status": "healthy", "database": "connected", "posts_count": result.count}
        except:
            return {"status": "degraded", "database": "error"}
    else:
        return {"status": "degraded", "database": "disconnected"}

@app.get("/posts", response_model=List[Post])
async def get_posts():
    try:
        if not supabase:
            raise HTTPException(status_code=500, detail="Database not connected")
        
        print("📝 Obteniendo posts...")
        
        # Primero, obtener todos los posts
        posts_response = supabase.table("posts").select("*").order('created_at', desc=True).execute()
        
        if not posts_response.data:
            print("ℹ️ No hay posts en la base de datos")
            return []
        
        print(f"📄 Encontrados {len(posts_response.data)} posts")
        
        posts_with_details = []
        
        for post in posts_response.data:
            try:
                # Obtener información del usuario
                profile_response = supabase.table("profiles").select("*").eq("id", post["user_id"]).execute()
                profile = profile_response.data[0] if profile_response.data else None
                
                # Obtener conteo de likes
                likes_response = supabase.table("likes").select("id", count="exact").eq("post_id", post["id"]).execute()
                likes_count = len(likes_response.data) if likes_response.data else 0
                
                post_data = {
                    "id": post["id"],
                    "user_id": post["user_id"],
                    "content": post["content"],
                    "image_url": post["image_url"],
                    "created_at": post["created_at"],
                    "username": profile["username"] if profile else "Usuario",
                    "full_name": profile["full_name"] if profile else "Usuario Desconocido",
                    "avatar_url": profile["avatar_url"] if profile else None,
                    "likes_count": likes_count,
                    "user_has_liked": False  # Por ahora siempre false
                }
                posts_with_details.append(post_data)
                
            except Exception as e:
                print(f"⚠️ Error procesando post {post['id']}: {e}")
                continue
        
        print(f"✅ Posts procesados: {len(posts_with_details)}")
        return posts_with_details
        
    except Exception as e:
        print(f"❌ Error grave obteniendo posts: {e}")
        raise HTTPException(status_code=500, detail=f"Error getting posts: {str(e)}")

@app.post("/posts")
async def create_post(post_data: PostCreate):
    try:
        if not supabase:
            raise HTTPException(status_code=500, detail="Database not connected")
        
        print("📝 Creando nuevo post...")
        
        # Para testing, usar un user_id fijo
        # En una app real, obtendrías esto del usuario autenticado
        test_user_id = "test-user-id"
        
        post = {
            "user_id": test_user_id,
            "content": post_data.content,
            "image_url": post_data.image_url
        }
        
        print(f"📤 Insertando post: {post}")
        result = supabase.table("posts").insert(post).execute()
        
        if result.data:
            print(f"✅ Post creado: {result.data[0]['id']}")
            
            # Obtener el perfil del usuario para la respuesta
            profile_response = supabase.table("profiles").select("*").eq("id", test_user_id).execute()
            profile = profile_response.data[0] if profile_response.data else None
            
            created_post = result.data[0]
            response_post = {
                "id": created_post["id"],
                "user_id": created_post["user_id"],
                "content": created_post["content"],
                "image_url": created_post["image_url"],
                "created_at": created_post["created_at"],
                "username": profile["username"] if profile else "Usuario",
                "full_name": profile["full_name"] if profile else "Usuario Test",
                "avatar_url": profile["avatar_url"] if profile else None,
                "likes_count": 0,
                "user_has_liked": False
            }
            
            return response_post
        else:
            print("❌ Error: No se pudo crear el post")
            raise HTTPException(status_code=400, detail="Error creating post")
            
    except Exception as e:
        print(f"❌ Error creando post: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/posts/{post_id}/like")
async def like_post(post_id: str):
    try:
        if not supabase:
            raise HTTPException(status_code=500, detail="Database not connected")
        
        test_user_id = "test-user-id"
        
        like_data = {
            "user_id": test_user_id,
            "post_id": post_id
        }
        
        result = supabase.table("likes").insert(like_data).execute()
        return {"message": "Post liked", "success": True}
        
    except Exception as e:
        print(f"❌ Error dando like: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/posts/{post_id}/like")
async def unlike_post(post_id: str):
    try:
        if not supabase:
            raise HTTPException(status_code=500, detail="Database not connected")
        
        test_user_id = "test-user-id"
        
        result = supabase.table("likes").delete().eq("post_id", post_id).eq("user_id", test_user_id).execute()
        return {"message": "Post unliked", "success": True}
        
    except Exception as e:
        print(f"❌ Error quitando like: {e}")
        raise HTTPException(status_code=400, detail=str(e))

# Endpoint para crear datos de prueba
@app.post("/test/create-sample-data")
async def create_sample_data():
    try:
        if not supabase:
            raise HTTPException(status_code=500, detail="Database not connected")
        
        # Crear un usuario de prueba si no existe
        test_user = {
            "id": "test-user-id",
            "username": "usuarioprueba",
            "full_name": "Usuario de Prueba"
        }
        
        supabase.table("profiles").upsert(test_user).execute()
        
        # Crear posts de prueba
        sample_posts = [
            {
                "user_id": "test-user-id",
                "content": "¡Hola! Este es mi primer post en la red social. 🎉"
            },
            {
                "user_id": "test-user-id", 
                "content": "Me encanta cómo está quedando esta aplicación. ¡Gran trabajo! 👏"
            },
            {
                "user_id": "test-user-id",
                "content": "¿Qué opinan del diseño azul y blanco? Me parece muy limpio. 💙"
            }
        ]
        
        for post in sample_posts:
            supabase.table("posts").insert(post).execute()
        
        return {"message": "Datos de prueba creados exitosamente", "success": True}
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("🚀 Iniciando servidor de Red Social...")
    print("📡 Servidor disponible en: http://localhost:8000")
    print("📚 Documentación API: http://localhost:8000/docs")
    print("❤️  Health check: http://localhost:8000/health")
    print("🧪 Crear datos prueba: POST http://localhost:8000/test/create-sample-data")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)