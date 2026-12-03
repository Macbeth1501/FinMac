-- 1. Create Banks Table
CREATE TABLE IF NOT EXISTS banks (
    bank_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bank_name TEXT NOT NULL UNIQUE
);

-- 2. Insert into Banks Table
INSERT OR IGNORE INTO banks (bank_name)
VALUES ('Axis'), ('SBI'), ('IndusInd'), ('Cash');


-- 3. Create Spending Group Type Table
CREATE TABLE IF NOT EXISTS spend_grp_type (
    spend_grp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    spend_grp_name TEXT NOT NULL UNIQUE
);

-- 4. Insert into Spending Group Type Table
INSERT OR IGNORE INTO spend_grp_type (spend_grp_name)
VALUES ('Spendable'), ('Savings'), ('Permanent Savings');

