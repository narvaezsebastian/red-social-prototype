# red-social-prototype
Prototipo de Red Social
Una red social moderna construida con FastAPI (Python), React y Supabase, con un diseño elegante en colores azul y blanco.

🚀 Características
✅ Autenticación de usuarios (Registro/Login)

✅ Crear y visualizar publicaciones

✅ Dar y quitar likes a publicaciones

✅ Perfiles de usuario

✅ Diseño responsive con tema azul y blanco

✅ Base de datos en tiempo real con Supabase

🛠️ Tecnologías Utilizadas
Backend: FastAPI (Python)

Frontend: React

Base de datos: Supabase (PostgreSQL)

Autenticación: Supabase Auth

Estilos: CSS personalizado

📋 Prerrequisitos
Antes de comenzar, asegúrate de tener instalado:

Python 3.8+ (Descargar aquí)

Node.js 16+ (Descargar aquí)

Git (Descargar aquí)

Cuenta en Supabase (Registrarse aquí)

🚀 Instalación Rápida
Sigue estos pasos para poner en marcha la aplicación:

1. Clonar el repositorio
bash
git clone https://github.com/tu-usuario/red-social-prototype.git
cd red-social-prototype
2. Configurar Supabase (Base de datos)
2.1 Crear proyecto en Supabase
Ve a Supabase y crea una cuenta

Crea un nuevo proyecto

Espera a que el proyecto esté listo (puede tomar 1-2 minutos)

2.2 Configurar las tablas de la base de datos
En el SQL Editor de Supabase, ejecuta este código SQL:

sql
-- Tabla de perfiles de usuario
CREATE TABLE profiles (
    id UUID REFERENCES auth.users ON DELETE CASCADE,
    username TEXT UNIQUE NOT NULL,
    full_name TEXT,
    avatar_url TEXT,
    bio TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    PRIMARY KEY (id)
);

-- Tabla de posts
CREATE TABLE posts (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES profiles(id) ON DELETE CASCADE,
    content TEXT NOT NULL,
    image_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Tabla de likes
CREATE TABLE likes (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES profiles(id) ON DELETE CASCADE,
    post_id UUID REFERENCES posts(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, post_id)
);

-- Habilitar RLS
ALTER TABLE profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE posts ENABLE ROW LEVEL SECURITY;
ALTER TABLE likes ENABLE ROW LEVEL SECURITY;

-- Políticas para desarrollo (más permisivas)
CREATE POLICY "Anyone can view profiles" ON profiles FOR SELECT USING (true);
CREATE POLICY "Anyone can insert profiles" ON profiles FOR INSERT WITH CHECK (true);
CREATE POLICY "Anyone can view posts" ON posts FOR SELECT USING (true);
CREATE POLICY "Anyone can insert posts" ON posts FOR INSERT WITH CHECK (true);
CREATE POLICY "Anyone can view likes" ON likes FOR SELECT USING (true);
CREATE POLICY "Anyone can insert likes" ON likes FOR INSERT WITH CHECK (true);
3. Configurar Backend (FastAPI)
3.1 Navegar a la carpeta backend
bash
cd backend
3.2 Instalar dependencias de Python
bash
# Windows
py -m pip install -r requirements.txt

# Linux/Mac
python3 -m pip install -r requirements.txt
3.3 Configurar variables de entorno
Crea un archivo .env en la carpeta backend con:

env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu_supabase_anon_key
Para obtener tus credenciales:

Ve a tu proyecto en Supabase

Ve a Settings > API

Copia la URL y anon public key

3.4 Ejecutar el servidor backend
bash
# Windows
py run.py

# Linux/Mac
python3 run.py
✅ El backend estará corriendo en: http://localhost:8000

📚 Documentación de la API: http://localhost:8000/docs

4. Configurar Frontend (React)
4.1 Abrir una NUEVA terminal y navegar al frontend
bash
cd frontend
4.2 Instalar dependencias de Node.js
bash
npm install
4.3 Configurar variables de entorno
Crea un archivo .env en la carpeta frontend con:

env
REACT_APP_SUPABASE_URL=https://tu-proyecto.supabase.co
REACT_APP_SUPABASE_ANON_KEY=tu_supabase_anon_key
Usa las mismas credenciales que en el backend

4.4 Ejecutar el frontend
bash
npm start
✅ El frontend estará corriendo en: http://localhost:3000

🎯 Uso de la Aplicación
Primera vez:
Abre http://localhost:3000 en tu navegador

Regístrate con un nuevo usuario

Inicia sesión con tus credenciales

Crea tu primera publicación

Funcionalidades disponibles:
👤 Registro e inicio de sesión

📝 Crear publicaciones

❤️ Dar like a publicaciones

👥 Ver perfiles de usuarios

🎨 Interfaz azul y blanca responsive

🗂️ Estructura del Proyecto
text
red-social-prototype/
├── backend/                 # API FastAPI
│   ├── main.py             # Servidor principal
│   ├── requirements.txt    # Dependencias Python
│   ├── run.py             # Script de inicio
│   └── .env               # Variables de entorno
├── frontend/              # Aplicación React
│   ├── src/
│   │   ├── components/    # Componentes React
│   │   ├── contexts/      # Contextos (Auth)
│   │   ├── pages/         # Páginas de la app
│   │   └── config/        # Configuración
│   ├── public/           # Archivos públicos
│   └── package.json      # Dependencias Node.js
└── README.md            # Este archivo
🐛 Solución de Problemas Comunes
Error: "ModuleNotFoundError: No module named 'uvicorn'"
bash
py -m pip install uvicorn==0.24.0
Error: "Python no se reconoce"
Asegúrate de que Python esté instalado y en el PATH

Durante la instalación de Python, marca "Add Python to PATH"

Error de CORS
Verifica que el backend esté en puerto 8000 y frontend en 3000

Revisa las variables de entorno en ambos archivos .env

No se ven los posts
Ve a http://localhost:8000/test/create-sample-data para crear datos de prueba

O crea manualmente posts desde la interfaz

Error de autenticación
Verifica que las credenciales de Supabase sean correctas

Asegúrate de que las políticas RLS estén configuradas

📝 Comandos Útiles
Backend
bash
# Ejecutar servidor
py run.py

# Instalar dependencias
py -m pip install -r requirements.txt

# Verificar salud de la API
curl http://localhost:8000/health
Frontend
bash
# Ejecutar en desarrollo
npm start

# Construir para producción
npm run build

# Instalar dependencias
npm install
🔧 Configuración Avanzada
Para producción:
Actualiza las URLs en las variables de entorno

Configura dominios en CORS del backend

Construye el frontend: npm run build

Sirve los archivos estáticos desde tu servidor

Variables de entorno adicionales:
env
# Backend
DATABASE_URL=tu_url_de_base_de_datos
JWT_SECRET=tu_jwt_secret

# Frontend  
REACT_APP_API_URL=http://localhost:8000
🤝 Contribuir
Haz fork del proyecto

Crea una rama para tu feature (git checkout -b feature/AmazingFeature)

Commit tus cambios (git commit -m 'Add some AmazingFeature')

Push a la rama (git push origin feature/AmazingFeature)

Abre un Pull Request

📄 Licencia
Este proyecto está bajo la Licencia MIT - ver el archivo LICENSE para más detalles.

👨‍💻 Autor
Tu Nombre

GitHub: @tu-usuario

LinkedIn: Tu Perfil

🙏 Agradecimientos
FastAPI

React

Supabase

Uvicorn




