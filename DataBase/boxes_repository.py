"""
Boxes repository.
Here all the CRUD operations over the boxes, will be execute.
"""
from connection import conn

# CREATE
def new_pallet():
    """Here is the function for creating a new box, it must recieved the validated data
    from the model 'BOX'. And will be call by the service"""
    cursor = conn.cursor()
    sql= """INSERT INTO BOXES TABLE ()"""

# READ


# UPDATE


# DELETE
