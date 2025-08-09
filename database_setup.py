#!/usr/bin/env python3
"""
PostgreSQL Database Setup for Color Analysis
"""

import psycopg2
from psycopg2 import sql

def setup_database(host='localhost', user='postgres', password='password', database='color_analysis'):
    """Setup the PostgreSQL database for color analysis"""
    try:
        # Connect to default postgres database first
        conn = psycopg2.connect(
            host=host,
            user=user,
            password=password,
            database='postgres'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        try:
            cursor.execute(f"CREATE DATABASE {database}")
            print(f"Database '{database}' created successfully")
        except psycopg2.errors.DuplicateDatabase:
            print(f"Database '{database}' already exists")
        
        cursor.close()
        conn.close()
        
        # Connect to the new database
        conn = psycopg2.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        cursor = conn.cursor()
        
        # Create table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS color_frequencies (
            id SERIAL PRIMARY KEY,
            color VARCHAR(50) NOT NULL,
            frequency INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        cursor.execute(create_table_query)
        conn.commit()
        
        print("Table 'color_frequencies' created successfully")
        
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        return False

if __name__ == "__main__":
    print("Setting up PostgreSQL database...")
    success = setup_database()
    if success:
        print("Database setup completed successfully!")
    else:
        print("Database setup failed!") 