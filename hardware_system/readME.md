# Your remaining important work should be:

- reports,
- dashboards,
- authentication,
- templates,
- analytics,
- charts,
- validations,
- UI/UX


# NYONDO Hardware System — Scrum Plan

## Project Goal
Develop a Django web application for NYONDO Company LTD to:
- Manage stock/inventory
- Record sales
- Manage supplier credit
- Manage salary earners deposit scheme
- Generate reports
- Manage different users and roles

---

# 1. Scrum Overview

## Product Owner
Me(diomede muzamiru)

## Scrum Master
me(diomede muzamiru)

## Development Team
me(diomede muzamiru)

---

# 2. Main Modules (Epics)

## Epic 1 — Project Setup
-[x] Create virtual environment
-[x] Install Django
-[x] Create Django project
-[x]Create apps
-[x] Configure settings
-[x] Setup Git 

---

## Epic 2 — Inventory Management
Features:
- Add products
- Edit products
- Delete products
- Product categories
- Stock quantities
- Low stock alerts
- Record stock arrival

## Epic 3 — Authentication & User Roles
Features:
- Login/logout
- User registration
- Role management
- Permissions

Roles:
- Admin
- Manager
- Supervisor
- Cashier
- Salesperson
- Stock Taker
- Accountant

---



Products include:
- Cement
- Nails
- Iron bars
- Iron sheets
- Wheelbarrows
- Wire mesh
- Barbed wires

---

## Epic 4 — Supplier Management
Features:
- Add suppliers
- Supplier contact records
- Supplier credit tracking
- Supplier payment records
- Supply history

---

## Epic 5 — Sales System
Features:
- Create sales
- Add multiple sale items
- Customer records
- Receipt generation
- Transport fee calculation
- Sales history

Business rules:
- Free transport within 10km for purchases above 500,000 UGX
- Otherwise add 30,000 UGX transport fee

---

## Epic 6 — Deposit Scheme System
Features:
- Register scheme customers
- Record deposits
- Generate temporary receipts
- Track customer balances
- Redeem goods

Requirements:
- National ID names
- NIN
- Valid phone number

Products allowed:
- Cement
- Iron sheets
- Iron bars

---

## Epic 7 — Reports & Dashboard
Features:
- Daily sales reports
- Stock reports
- Low stock reports
- Supplier debt reports
- Deposit scheme reports
- Dashboard analytics

---

# 3. Sprint Plan

---

# Sprint 1 — Project Foundation
Duration: 2 days

## Tasks
- [x] Create venv
- [x] Install Django
- [x] Create Django project
- [x] Create apps
- [x] Add apps to INSTALLED_APPS
- [x] Create initial models
- [x] Run migrations
- [x] Register models in admin
- [x] Create superuser
- [ ] Test admin panel

## Goal
Making the Backend structure ready.

---

# Sprint 2 — Inventory System
Duration: 3 days

## Tasks
- [x] Create Category model
- [x] Create Product model
- [ ] Create StockEntry model
- [ ] Create inventory URLs
- [ ] Create inventory views
- [ ] Create inventory templates
- [ ] Add product forms
- [ ] Product CRUD
- [ ] Stock update logic

## Goal
Inventory management fully working.

---

# Sprint 3 — Sales System
Duration: 4–6 days

## Tasks
- [ ] Create Customer model
- [ ] Create Sale model
- [ ] Create SaleItem model
- [ ] Create sales forms
- [ ] Create sales views
- [ ] Generate receipts
- [ ] Reduce stock after sale
- [ ] Add transport fee logic
- [ ] Create sales history page

## Goal
Sales workflow operational.

---

# Sprint 4 — Supplier Management
Duration: 2–4 days

## Tasks
- [ ] Create Supplier model
- [ ] Create SupplierCredit model
- [ ] Create SupplierPayment model
- [ ] Record supplier deliveries
- [ ] Record supplier payments
- [ ] Supplier debt calculations

## Goal
Supplier and credit system functional.

---

# Sprint 5 — Deposit Scheme
Duration: 3–5 days

## Tasks
- [ ] Create SchemeCustomer model
- [ ] Create Deposit model
- [ ] Create Withdrawal model
- [ ] Register scheme customers
- [ ] Record deposits
- [ ] Balance calculations
- [ ] Temporary receipts

## Goal
Deposit scheme operational.

---

# Sprint 6 — Authentication & Roles
Duration: 2–4 days

## Tasks
- [ ] Login page
- [ ] Logout
- [ ] Restrict pages by role
- [ ] Staff permissions
- [ ] User dashboards

## Goal
Secure role-based access.

---

# Sprint 7 — Reports & Dashboard
Duration: 3–5 days

## Tasks
- [ ] Sales reports
- [ ] Inventory reports
- [ ] Low stock alerts
- [ ] Dashboard statistics
- [ ] Charts/graphs
- [ ] Export reports

## Goal
Management reporting system complete.

---

# Sprint 8 — UI/UX Polish
Duration: Remaining time

## Tasks
- [ ] Improve templates
- [ ] Add CSS styling
- [ ] Responsive layout
- [ ] Improve navigation
- [ ] Add icons
- [ ] Improve dashboard appearance

## Goal
Professional and clean final system.

---

# 4. Product Backlog

## High Priority
- Inventory management
- Sales recording
- Deposit scheme
- Supplier credit
- Authentication

## Medium Priority
- Dashboard analytics
- Transport calculations
- Reports

## Low Priority
- SMS notifications
- Email notifications
- Advanced analytics

---

# 5. Database Planning

## Main Models

### accounts
- UserProfile
- Role

### inventory
- Category
- Product
- StockEntry

### sales
- Customer
- Sale
- SaleItem

### suppliers
- Supplier
- SupplierCredit
- SupplierPayment

### schemes
- SchemeCustomer
- Deposit
- Withdrawal

---

# 6. Current Progress Tracker

## Completed
- [x] Setup project folder
- [x] Create virtual environment
- [x] Create Django project
- [x] Create Django apps

## In Progress
- [ ] Designing models

## Not Started
- [ ] Migrations
- [ ] Admin setup
- [ ] Views
- [ ] Templates
- [ ] Forms
- [ ] Authentication
- [ ] Reports

---

# 7. Immediate Next Tasks

## Today
- Finish inventory models
- Finish supplier models
- Run migrations
- Register models in admin

## Tomorrow
- Create inventory CRUD
- Create product pages
- Test database operations

---

# 8. Notes

Important development order:
1. Models
2. Migrations
3. Admin
4. URLs
5. Views
6. Forms
7. Templates
8. Styling



