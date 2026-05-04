# Actividad: Cassandra-Python

Para configurar el servidor es necesario entrar al directorio `./BACKEND` y realizar las siguientes acciones.

## 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 2. Configurar el .env

Copia `.env.example` como `.env` y rellena:

```env
TOKEN=AstraCS:XX:XXX...

API_ENDPOINT=https://TU-DB-ID-us-east-2.apps.astra.datastax.com
```

**¿Dónde los encuentro?**

- `TOKEN` → Astra Dashboard → tu DB → **Settings → Generate Token** → rol: **Database Administrator**

> Es necesario este rol para crear tablas para el setup_db.

- `API_ENDPOINT` → Astra Dashboard → tu DB → botón **Connect** → copia la URL que aparece

---

## 3. Setup inicial (solo una vez)

```bash
python setup_db.py
```

Esto crea la colección `users` e inserta 3 usuarios de prueba.

---

## 4. Correr el servidor

```bash
python app.py
```

El servidor corre en `http://localhost:5000`

---

## Endpoints disponibles

| Método | Ruta             | Descripción              |
|--------|------------------|--------------------------|
| GET    | /users           | Lista todos los usuarios |
| GET    | /users/\<id\>    | Obtiene uno por ID       |
| POST   | /users           | Crea un usuario          |
| PUT    | /users/\<id\>    | Actualiza un usuario     |
| DELETE | /users/\<id\>    | Elimina un usuario       |

### Ejemplo POST
```json
{
  "name": "Oliver",
  "email": "oliver@example.com",
  "role": "admin"
}
```
