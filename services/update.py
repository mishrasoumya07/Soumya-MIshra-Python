from config.db_config import get_connection

def update_student(stu_id=1, stu_name=None, stu_age=None, stu_reg_no=None):
    connnection=get_connection()
    cursor = connnection.cursor()  
    query = """UPDATE all_students SET 
    stu_name=%s, stu_age=%s, stu_reg_no=%s
    WHERE id=%s
    """
    try:
        with connnection.cursor() as cursor:
            cursor.execute(query, (stu_name, stu_age, stu_reg_no, stu_id))
            connnection.commit()
            return True, "Student updated successfully"
    except Exception as e:
        connnection.rollback()
        return False, str(e)
    finally:
        connnection.close()