-- =========================
-- DROP OLD TABLES (SAFE RESET)
-- =========================
DROP TABLE IF EXISTS shipments;
DROP TABLE IF EXISTS suppliers;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS inventory;
DROP TABLE IF EXISTS warehouses;
DROP TABLE IF EXISTS products;

-- =========================
-- PRODUCTS
-- =========================
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT
);

INSERT INTO products VALUES
(1,'Laptop','Electronics'),
(2,'Mobile','Electronics'),
(3,'T-Shirt','Clothing'),
(4,'Jeans','Clothing'),
(5,'Rice','Food'),
(6,'Wheat','Food'),
(7,'TV','Electronics'),
(8,'Shoes','Clothing'),
(9,'Milk','Food'),
(10,'Headphones','Electronics');

-- =========================
-- WAREHOUSES (LOW CAPACITY → OVERLOAD)
-- =========================
CREATE TABLE warehouses (
    warehouse_id INTEGER PRIMARY KEY,
    location TEXT,
    capacity INTEGER
);

INSERT INTO warehouses VALUES
(1,'Bangalore',600),
(2,'Mumbai',700),
(3,'Delhi',700),
(4,'Chennai',650),
(5,'Hyderabad',550);

-- =========================
-- INVENTORY (MULTIPLE WAREHOUSE + LOW + HIGH STOCK)
-- =========================
CREATE TABLE inventory (
    inventory_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    warehouse_id INTEGER,
    stock_level INTEGER,
    reorder_level INTEGER,
    FOREIGN KEY(product_id) REFERENCES products(product_id),
    FOREIGN KEY(warehouse_id) REFERENCES warehouses(warehouse_id),
    UNIQUE(product_id, warehouse_id)
);

INSERT INTO inventory VALUES
-- 🔴 LOW STOCK (will trigger alert)
(1,1,1,20,50),
(2,2,1,30,50),

-- 🟡 NORMAL
(3,3,2,80,50),
(4,4,2,60,50),

-- 🟢 HIGH STOCK (overstock)
(5,5,3,400,100),
(6,6,3,350,100),

-- MIX
(7,7,4,120,50),
(8,8,4,25,50),   -- LOW STOCK
(9,9,5,200,50),
(10,10,5,40,50), -- LOW STOCK

-- EXTRA (same product in multiple warehouses)
(11,1,2,300,50),
(12,2,3,250,50),
(13,3,4,90,50),
(14,4,5,70,50),
(15,5,1,500,100),
(16,6,2,450,100);

-- =========================
-- ORDERS (PERFECT TIME SERIES)
-- =========================
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    quantity INTEGER,
    order_date DATE,
    delivery_date DATE,
    status TEXT,
    FOREIGN KEY(product_id) REFERENCES products(product_id)
);

INSERT INTO orders VALUES
-- 🔷 PRODUCT 1 (Increasing demand 📈)
(1,1,5,'2026-03-01','2026-03-03','Delivered'),
(2,1,6,'2026-03-02','2026-03-04','Delivered'),
(3,1,7,'2026-03-03','2026-03-05','Delivered'),
(4,1,8,'2026-03-04','2026-03-06','Delayed'),
(5,1,9,'2026-03-05','2026-03-07','Delivered'),
(6,1,10,'2026-03-06','2026-03-08','Delivered'),
(7,1,11,'2026-03-07','2026-03-09','Delivered'),
(8,1,12,'2026-03-08','2026-03-10','Pending'),
(9,1,13,'2026-03-09','2026-03-11','Delivered'),
(10,1,14,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 2 (Stable demand ➖)
(11,2,5,'2026-03-01','2026-03-03','Delivered'),
(12,2,5,'2026-03-02','2026-03-04','Delivered'),
(13,2,6,'2026-03-03','2026-03-05','Delivered'),
(14,2,5,'2026-03-04','2026-03-06','Delayed'),
(15,2,6,'2026-03-05','2026-03-07','Delivered'),
(16,2,5,'2026-03-06','2026-03-08','Delivered'),
(17,2,6,'2026-03-07','2026-03-09','Pending'),
(18,2,5,'2026-03-08','2026-03-10','Delivered'),
(19,2,6,'2026-03-09','2026-03-11','Delivered'),
(20,2,5,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 3 (Decreasing demand 📉)
(21,3,10,'2026-03-01','2026-03-03','Delivered'),
(22,3,9,'2026-03-02','2026-03-04','Delivered'),
(23,3,8,'2026-03-03','2026-03-05','Delivered'),
(24,3,7,'2026-03-04','2026-03-06','Delayed'),
(25,3,6,'2026-03-05','2026-03-07','Delivered'),
(26,3,5,'2026-03-06','2026-03-08','Delivered'),
(27,3,4,'2026-03-07','2026-03-09','Delivered'),
(28,3,3,'2026-03-08','2026-03-10','Pending'),
(29,3,2,'2026-03-09','2026-03-11','Delivered'),
(30,3,2,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 4 (Random demand 🔀)
(31,4,3,'2026-03-01','2026-03-03','Delivered'),
(32,4,7,'2026-03-02','2026-03-04','Delivered'),
(33,4,2,'2026-03-03','2026-03-05','Pending'),
(34,4,8,'2026-03-04','2026-03-06','Delayed'),
(35,4,5,'2026-03-05','2026-03-07','Delivered'),
(36,4,9,'2026-03-06','2026-03-08','Delivered'),
(37,4,4,'2026-03-07','2026-03-09','Delivered'),
(38,4,6,'2026-03-08','2026-03-10','Pending'),
(39,4,7,'2026-03-09','2026-03-11','Delivered'),
(40,4,3,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 5 (Seasonal spike 🔺)
(41,5,2,'2026-03-01','2026-03-03','Delivered'),
(42,5,3,'2026-03-02','2026-03-04','Delivered'),
(43,5,4,'2026-03-03','2026-03-05','Delivered'),
(44,5,10,'2026-03-04','2026-03-06','Delayed'),
(45,5,15,'2026-03-05','2026-03-07','Delivered'),
(46,5,20,'2026-03-06','2026-03-08','Delivered'),
(47,5,12,'2026-03-07','2026-03-09','Delivered'),
(48,5,8,'2026-03-08','2026-03-10','Pending'),
(49,5,5,'2026-03-09','2026-03-11','Delivered'),
(50,5,3,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 6 (Increasing 📈)
(51,6,5,'2026-03-01','2026-03-03','Delivered'),
(52,6,6,'2026-03-02','2026-03-04','Delivered'),
(53,6,7,'2026-03-03','2026-03-05','Delivered'),
(54,6,8,'2026-03-04','2026-03-06','Delayed'),
(55,6,9,'2026-03-05','2026-03-07','Delivered'),
(56,6,10,'2026-03-06','2026-03-08','Delivered'),
(57,6,11,'2026-03-07','2026-03-09','Delivered'),
(58,6,12,'2026-03-08','2026-03-10','Pending'),
(59,6,13,'2026-03-09','2026-03-11','Delivered'),
(60,6,14,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 7 (Stable ➖)
(61,7,5,'2026-03-01','2026-03-03','Delivered'),
(62,7,5,'2026-03-02','2026-03-04','Delivered'),
(63,7,6,'2026-03-03','2026-03-05','Delivered'),
(64,7,5,'2026-03-04','2026-03-06','Delayed'),
(65,7,6,'2026-03-05','2026-03-07','Delivered'),
(66,7,5,'2026-03-06','2026-03-08','Delivered'),
(67,7,6,'2026-03-07','2026-03-09','Pending'),
(68,7,5,'2026-03-08','2026-03-10','Delivered'),
(69,7,6,'2026-03-09','2026-03-11','Delivered'),
(70,7,5,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 8 (Decreasing 📉)
(71,8,10,'2026-03-01','2026-03-03','Delivered'),
(72,8,9,'2026-03-02','2026-03-04','Delivered'),
(73,8,8,'2026-03-03','2026-03-05','Delivered'),
(74,8,7,'2026-03-04','2026-03-06','Delayed'),
(75,8,6,'2026-03-05','2026-03-07','Delivered'),
(76,8,5,'2026-03-06','2026-03-08','Delivered'),
(77,8,4,'2026-03-07','2026-03-09','Delivered'),
(78,8,3,'2026-03-08','2026-03-10','Pending'),
(79,8,2,'2026-03-09','2026-03-11','Delivered'),
(80,8,2,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 9 (Gradual increase 📈)
(81,9,2,'2026-03-01','2026-03-03','Delivered'),
(82,9,3,'2026-03-02','2026-03-04','Delivered'),
(83,9,4,'2026-03-03','2026-03-05','Delivered'),
(84,9,5,'2026-03-04','2026-03-06','Pending'),
(85,9,6,'2026-03-05','2026-03-07','Delivered'),
(86,9,7,'2026-03-06','2026-03-08','Delivered'),
(87,9,8,'2026-03-07','2026-03-09','Delivered'),
(88,9,9,'2026-03-08','2026-03-10','Delayed'),
(89,9,10,'2026-03-09','2026-03-11','Delivered'),
(90,9,11,'2026-03-10','2026-03-12','Delivered'),

-- 🔷 PRODUCT 10 (Mixed pattern 🔀)
(91,10,5,'2026-03-01','2026-03-03','Delivered'),
(92,10,7,'2026-03-02','2026-03-04','Delivered'),
(93,10,6,'2026-03-03','2026-03-05','Delivered'),
(94,10,8,'2026-03-04','2026-03-06','Delayed'),
(95,10,9,'2026-03-05','2026-03-07','Delivered'),
(96,10,7,'2026-03-06','2026-03-08','Delivered'),
(97,10,10,'2026-03-07','2026-03-09','Delivered'),
(98,10,6,'2026-03-08','2026-03-10','Pending'),
(99,10,11,'2026-03-09','2026-03-11','Delivered'),
(100,10,8,'2026-03-10','2026-03-12','Delivered');

-- =========================
-- SUPPLIERS
-- =========================
CREATE TABLE suppliers (
    supplier_id INTEGER PRIMARY KEY,
    name TEXT,
    reliability_score REAL
);

INSERT INTO suppliers VALUES
(1,'ABC Traders',0.9),
(2,'XYZ Suppliers',0.8),
(3,'Global Supply Co',0.85);

-- =========================
-- SHIPMENTS
-- =========================
CREATE TABLE shipments (
    shipment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    supplier_id INTEGER,
    dispatch_date DATE,
    delivery_date DATE,
    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(supplier_id) REFERENCES suppliers(supplier_id)
);

INSERT INTO shipments VALUES
(1,1,1,'2026-03-01','2026-03-03'),
(2,2,2,'2026-03-02','2026-03-04'),
(3,3,3,'2026-03-03','2026-03-05');