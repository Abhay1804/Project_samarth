# Initializes a small SQLite DB with sample rainfall and crop production data.
import sqlite3
conn = sqlite3.connect('sample_data.sqlite')
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS rainfall (state TEXT, year INTEGER, total_mm REAL, source_title TEXT, source_url TEXT)')
c.execute('CREATE TABLE IF NOT EXISTS crop_production (state TEXT, district TEXT, year INTEGER, crop TEXT, production_tonnes REAL, source_title TEXT, source_url TEXT)')
# Insert sample data (mock)
rain = [
    ('Maharashtra', 2018, 950.0, 'IMD - Annual rainfall by state (mock)', 'https://data.gov.in/dataset/imd-rainfall-mock'),
    ('Maharashtra', 2019, 1100.0, 'IMD - Annual rainfall by state (mock)', 'https://data.gov.in/dataset/imd-rainfall-mock'),
    ('Maharashtra', 2020, 1200.0, 'IMD - Annual rainfall by state (mock)', 'https://data.gov.in/dataset/imd-rainfall-mock'),
    ('Karnataka', 2018, 800.0, 'IMD - Annual rainfall by state (mock)', 'https://data.gov.in/dataset/imd-rainfall-mock'),
    ('Karnataka', 2019, 900.0, 'IMD - Annual rainfall by state (mock)', 'https://data.gov.in/dataset/imd-rainfall-mock'),
    ('Karnataka', 2020, 950.0, 'IMD - Annual rainfall by state (mock)', 'https://data.gov.in/dataset/imd-rainfall-mock'),
]
c.executemany('INSERT INTO rainfall VALUES (?,?,?,?,?)', rain)
c.executemany('INSERT INTO crop_production VALUES (?,?,?,?,?,?,?)', [
    ('Maharashtra','Pune',2018,'Sugarcane',150000.0,'MAF - Crop Production (mock)','https://data.gov.in/dataset/maf-crop-mock'),
    ('Maharashtra','Satara',2019,'Rice',83000.0,'MAF - Crop Production (mock)','https://data.gov.in/dataset/maf-crop-mock'),
    ('Maharashtra','Nashik',2020,'Cotton',12000.0,'MAF - Crop Production (mock)','https://data.gov.in/dataset/maf-crop-mock'),
    ('Karnataka','Bengaluru Rural',2018,'Sugarcane',90000.0,'MAF - Crop Production (mock)','https://data.gov.in/dataset/maf-crop-mock'),
    ('Karnataka','Mysore',2019,'Rice',72000.0,'MAF - Crop Production (mock)','https://data.gov.in/dataset/maf-crop-mock'),
    ('Karnataka','Dharwad',2020,'Cotton',8000.0,'MAF - Crop Production (mock)','https://data.gov.in/dataset/maf-crop-mock'),
])
conn.commit()
conn.close()
print('Initialized sample_data.sqlite with mock rows.')
