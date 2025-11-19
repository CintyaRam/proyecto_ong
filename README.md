# Proyecto ONG – Sistema de Gestión de Voluntarios y Eventos

Este proyecto es una aplicación web desarrollada con **Django**, **MySQL** y **Bootstrap 5**, cuyo objetivo es gestionar voluntarios y eventos para una organización social.  
Incluye CRUD completo y uso explícito del ORM según los requerimientos académicos.

---

## 🚀 Tecnologías utilizadas

- Python 3.x  
- Django 5.x  
- MySQL  
- mysqlclient  
- Bootstrap 5  
- HTML + CSS  
- Django ORM  

---

## 📂 Estructura del proyecto

```
proyecto_ong/
│
├── proyecto_ong/          # Configuración global
├── eventos/               # App principal
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       ├── home.html
│       ├── voluntarios/
│       └── eventos/
└── manage.py
```

---

## ⚙ Instalación y configuración

### 1️⃣ Crear entorno virtual

```
python -m venv venv  
source venv/bin/activate     # Linux/Mac  
venv\Scripts\activate        # Windows  
```

---

### 2️⃣ Instalar dependencias

```
pip install -r requirements.txt
```

---

### 3️⃣ Configurar MySQL en settings.py

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'proyecto_ong',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '3306'
    }
}
```

---

### 4️⃣ Ejecutar migraciones

```
python manage.py makemigrations  
python manage.py migrate  
```

---

### 5️⃣ Ejecutar servidor

```
python manage.py runserver  
```

---

## 🧩 Modelos implementados

### **Voluntario**
- nombre  
- email  
- teléfono  
- fecha_registro (auto generado)

### **Evento**
- título  
- descripción  
- fecha  
- voluntarios (relación ManyToMany)

---

## 📌 Uso del ORM (Requerimiento académico)

### ✔ Obtener todos los voluntarios
```python
voluntarios = Voluntario.objects.all()
```

### ✔ Obtener todos los eventos
```python
eventos = Evento.objects.all()
```

### ✔ Obtener voluntario por ID con get()
```python
voluntario = Voluntario.objects.get(id=id)
```

### ✔ Obtener evento por ID con get()
```python
evento = Evento.objects.get(id=id)
```

---

## 🖼 Interfaz y navegación

La app incluye:

- Página **home** atractiva  
- Navbar funcional  
- CRUD completo  
- Vistas con funciones usando ORM explícito  
- Formularios con Bootstrap  
- Botones de ver detalle, editar y eliminar  

---

## 📚 Requerimientos cumplidos

✔ ORM explícito  
✔ Listar registros  
✔ Obtener registro por ID (`get`)  
✔ CRUD completo  
✔ CBV + FBV  
✔ Navegación funcional  
✔ Integración con Bootstrap  

---

## 👩‍💻 Autora

**Cintya Ramírez**  
Full Stack Python | Analista Programador