"""Connection with MySQL"""
import mysql.connector

conn = mysql.connector.connect(
    host='127.0.0.1',
    user='dev_user',
    password='',
    port="3306",
    database='WAREHOUSE',
)
