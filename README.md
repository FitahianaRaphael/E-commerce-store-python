# 🛒 E-Commerce REST API

Backend API complet pour une plateforme e-commerce avec Flask, SQLAlchemy et PostgreSQL.

## 📁 Structure du Projet

```
ecommerce_api/
├── app/
│   ├── models/              # Modèles de base de données
│   │   ├── user.py         # User, Address
│   │   ├── product.py      # Product, Category
│   │   ├── order.py        # Order, OrderItem
│   │   └── extra.py        # CartItem, Review, Wishlist
│   ├── routes/             # Endpoints API
│   │   ├── auth.py        # Authentification
│   │   ├── users.py       # Gestion utilisateurs
│   │   ├── products.py    # CRUD produits
│   │   ├── categories.py  # Catégories
│   │   ├── cart.py        # Panier
│   │   ├── orders.py      # Commandes
│   │   ├── payments.py    # Paiements
│   │   ├── reviews.py     # Avis clients
│   │   └── wishlist.py    # Liste de souhaits
│   ├── services/          # Logique métier
│   └── utils/             # Utilitaires
├── config/                # Configuration
├── migrations/            # Migrations DB
├── static/uploads/        # Fichiers uploadés
├── .env                   # Variables d'environnement
├── .gitignore            # Fichiers à ignorer
├── requirements.txt      # Dépendances Python
├── run.py               # Point d'entrée
└── README.md            # Documentation
```

## 🚀 Fonctionnalités

### ✅ Authentification
- Register/Login avec JWT
- Hash de mot de passe (Bcrypt)
- Access & Refresh tokens
- Profil utilisateur

### ✅ Gestion des Produits
- CRUD complet (Create, Read, Update, Delete)
- Recherche & filtres (prix, catégorie)
- Pagination
- Tri (prix, date, popularité)
- Images multiples
- Stock management
- SKU unique
- Featured products

### ✅ Catégories
- Catégories hiérarchiques (parent/child)
- Image par catégorie
- Slug SEO-friendly

### ✅ Panier
- Ajouter/Retirer produits
- Mise à jour quantités
- Calcul total automatique
- Panier persistant

### ✅ Commandes
- Création de commande
- Historique des commandes
- Statuts (pending, processing, shipped, delivered)
- Calcul automatique (subtotal, tax, shipping)
- Adresse de livraison
- Tracking number
- Notes client/admin

### ✅ Avis & Notes
- Rating 1-5 étoiles
- Commentaires
- Verified purchase badge
- Vote utile/pas utile

### ✅ Wishlist
- Ajouter aux favoris
- Retirer des favoris
- Voir tous les favoris

### ✅ Paiements
- Intégration Stripe (ready)
- Statut de paiement
- Historique des transactions

## 🛠️ Installation

### Prérequis
- Python 3.8+
- PostgreSQL (ou SQLite pour dev)

### Installation

```bash
# 1. Créer environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 2. Installer dépendances
pip install -r requirements.txt

# 3. Configurer .env (déjà créé, modifier selon vos besoins)

# 4. Initialiser base de données
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 5. Lancer l'application
python run.py
```

L'API sera disponible sur **http://localhost:5000**

## 📋 API Endpoints

### Authentication (`/api/auth`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/register` | Inscription | No |
| POST | `/login` | Connexion | No |
| GET | `/me` | Profil actuel | Yes |

### Products (`/api/products`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/` | Liste produits | No |
| GET | `/<id>` | Détails produit | No |
| POST | `/` | Créer produit | Admin |

**Query Params pour GET /products:**
- `page` — Numéro de page
- `per_page` — Items par page
- `search` — Recherche texte
- `category_id` — Filtrer par catégorie
- `min_price` / `max_price` — Fourchette de prix
- `sort` — `price_asc`, `price_desc`, `created_at`

### Cart (`/api/cart`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/` | Voir panier | Yes |
| POST | `/add` | Ajouter au panier | Yes |
| DELETE | `/<item_id>` | Retirer du panier | Yes |

### Orders (`/api/orders`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/` | Mes commandes | Yes |
| GET | `/<id>` | Détail commande | Yes |
| POST | `/` | Créer commande | Yes |

### Reviews (`/api/reviews`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/` | Créer avis | Yes |

### Wishlist (`/api/wishlist`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/` | Ma wishlist | Yes |
| POST | `/add` | Ajouter favori | Yes |
| DELETE | `/<product_id>` | Retirer favori | Yes |

### Categories (`/api/categories`)
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/` | Liste catégories | No |

## 💾 Base de Données

### Modèles

**Users** — Utilisateurs (clients & admins)
- email, username, password
- first_name, last_name, phone
- is_admin, is_active

**Addresses** — Adresses de livraison
- user_id (FK)
- full_name, phone, address, city, country
- is_default

**Products** — Produits
- name, slug, description
- price, compare_price, cost_price
- sku, stock_quantity
- category_id (FK)
- brand, tags, images
- is_active, is_featured

**Categories** — Catégories
- name, slug, description
- parent_id (hiérarchie)

**Orders** — Commandes
- order_number, user_id (FK)
- status, payment_status
- subtotal, tax, shipping_cost, total
- shipping_address
- tracking_number

**OrderItems** — Articles de commande
- order_id (FK), product_id (FK)
- product_name, quantity, price

**CartItems** — Panier
- user_id (FK), product_id (FK)
- quantity

**Reviews** — Avis
- product_id (FK), user_id (FK)
- rating (1-5), title, comment
- verified_purchase

**Wishlist** — Favoris
- user_id (FK), product_id (FK)

### Relations

```
User (1) ─── (N) Address
User (1) ─── (N) Order
User (1) ─── (N) CartItem
User (1) ─── (N) Review
User (1) ─── (N) Wishlist

Product (1) ─── (N) CartItem
Product (1) ─── (N) OrderItem
Product (1) ─── (N) Review
Product (1) ─── (N) Wishlist
Product (N) ─── (1) Category

Order (1) ─── (N) OrderItem
```

## 🔐 Sécurité

✅ **JWT Authentication**
✅ **Password hashing** (Bcrypt)
✅ **SQL Injection protection** (SQLAlchemy ORM)
✅ **CORS** configuré
✅ **Admin-only routes**
✅ **Input validation**

## 🧪 Exemples d'utilisation

### Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"pass123"}'
```

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"pass123"}'
```

### Get Products
```bash
curl http://localhost:5000/api/products?page=1&per_page=20
```

### Add to Cart
```bash
curl -X POST http://localhost:5000/api/cart/add \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"product_id":1,"quantity":2}'
```

### Create Order
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_address": {
      "shipping_full_name": "John Doe",
      "shipping_phone": "+123456789",
      "shipping_address_line1": "123 Main St",
      "shipping_city": "Paris",
      "shipping_postal_code": "75001",
      "shipping_country": "France"
    }
  }'
```

## 🔧 Configuration

Toutes les variables d'environnement sont dans `.env` :

```env
# Database
DATABASE_URL=postgresql://user:pass@localhost/ecommerce_db

# JWT
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret

# Stripe
STRIPE_SECRET_KEY=sk_test_xxx

# Business
DEFAULT_TAX_RATE=0.20
FREE_SHIPPING_THRESHOLD=50.00
SHIPPING_COST=5.99
```

## 📦 Déploiement

### Avec Gunicorn (Production)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Avec Docker

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

## 📝 TODO / Améliorations

- [ ] Coupons & codes promo
- [ ] Filtres avancés (marque, couleur, taille)
- [ ] Variants de produits (couleurs, tailles)
- [ ] Upload d'images
- [ ] Email notifications (confirmation commande, shipping)
- [ ] Admin dashboard API
- [ ] Analytics
- [ ] Payment webhook Stripe
- [ ] Recherche full-text
- [ ] Recommendations

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature
3. Commit les changements
4. Push vers la branche
5. Créer une Pull Request

## 📄 License

MIT License

---

**🛒 E-Commerce API — Prêt pour la production !**
