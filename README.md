# Custom Authentication & Access Control System

## 1️⃣ Цель проекта

Backend-приложение с собственной системой аутентификации и авторизации, позволяющей:

- Регистрацию, вход, выход, редактирование профиля, мягкое удаление пользователя.
- Разграничение прав доступа к ресурсам через роли и разрешения.
- Управление ролями и разрешениями через админку Django и API.

---

## 2️⃣ Структура БД

### Таблица `User`  

| Поле         | Тип         | Описание |
|--------------|------------|----------|
| id           | int (PK)   | Идентификатор пользователя |
| first_name   | varchar    | Имя пользователя |
| last_name    | varchar    | Фамилия/отчество (необязательно) |
| email        | varchar    | Уникальный email |
| password     | varchar    | Хеш пароля |
| is_active    | boolean    | Аккаунт активен/деактивирован |
| is_admin     | boolean    | Флаг суперпользователя |
| created_at   | datetime   | Дата создания |

### Таблица `Role`

| Поле  | Тип       | Описание |
|-------|-----------|----------|
| id    | int (PK)  | Идентификатор роли |
| name  | varchar   | Название роли (admin, editor, viewer) |

### Таблица `UserRole`

| Поле      | Тип      | Описание |
|-----------|----------|----------|
| id        | int (PK) | Идентификатор |
| user_id   | FK       | Ссылка на пользователя |
| role_id   | FK       | Ссылка на роль |

### Таблица `Permission`

| Поле       | Тип      | Описание |
|------------|---------|----------|
| id         | int (PK)| Идентификатор |
| role_id    | FK      | Ссылка на роль |
| resource   | varchar | Ресурс (например, "products") |
| can_read   | bool    | Разрешение на чтение |
| can_create | bool    | Разрешение на создание |
| can_update | bool    | Разрешение на редактирование |
| can_delete | bool    | Разрешение на удаление |

---

## 3️⃣ Тестовые данные

### Users

| id | first_name | email              | password | is_active | is_admin |
|----|------------|------------------|----------|-----------|----------|
| 1  | Admin      | admin@example.com | ******** | True      | True     |
| 2  | Editor     | editor@example.com| ******** | True      | False    |
| 3  | Viewer     | viewer@example.com| ******** | True      | False    |

### Roles

| id | name   |
|----|--------|
| 1  | admin  |
| 2  | editor |
| 3  | viewer |

### UserRole

| id | user_id | role_id |
|----|---------|---------|
| 1  | 1       | 1       |
| 2  | 2       | 2       |
| 3  | 3       | 3       |

### Permission

| id | role_id | resource | can_read | can_create | can_update | can_delete |
|----|---------|----------|----------|------------|------------|------------|
| 1  | 1       | products | True     | True       | True       | True       |
| 2  | 2       | products | True     | True       | True       | False      |
| 3  | 3       | products | True     | False      | False      | False      |

---

## 4️⃣ Правила обработки запросов

1. **Аутентификация:** JWT токен проверяется через header:

- Если токен отсутствует или недействителен → `401 Unauthorized`.

2. **Разграничение прав:**

- Функция `has_permission(user, resource, action)` проверяет права через таблицу `Permission`.
- Если пользователь не имеет доступа → `403 Forbidden`.

---

## 5️⃣ Endpoints API

### 🔹 Аутентификация

**Login:**  


**Body JSON:**
```json
{
  "email": "admin@example.com",
  "password": "admin123"
}
