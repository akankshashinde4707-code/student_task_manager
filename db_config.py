import mysql.connector

#Database connection Details
def get_database_connection():
    connection=mysql.connector.connect(
        
         host= "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
         user= "2E4Fd62aVZpXmWq.root",
         password= "Rhrfby6uQ7aQSs1Z",
         database= "student_task_manager",
         port= "4000"

    )

    return connection