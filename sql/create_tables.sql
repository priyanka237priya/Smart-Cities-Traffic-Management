
CREATE TABLE traffic (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT,
    vehicle_count INTEGER,
    average_speed REAL,
    congestion_level TEXT
);

CREATE TABLE grievances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    complaint TEXT,
    category TEXT,
    status TEXT
);
