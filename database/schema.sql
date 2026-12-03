-- 1. Create Banks Table
CREATE TABLE IF NOT EXISTS banks (
    bank_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bank_name TEXT NOT NULL UNIQUE
);

--2 Insert into Banks Table
INSERT INTO banks (bank_name) Values ('Axis'), ('SBI'), ('IndusInd');
