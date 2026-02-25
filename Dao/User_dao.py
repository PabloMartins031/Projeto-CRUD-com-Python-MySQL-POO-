from Datebase import create_connect
from models.User import User

class UserDao:
    def save(self,user):
        conect=create_connect()
        cursor=conect.cursor()

        sql="INSERT INTO users (name, email) VALUES (%s, %s)"
        values=(user.name,user.email)

        cursor.execute(sql,values)
        conect.commit()

        cursor.close()
        conect.close()

    def view(self):
        conect=create_connect()
        cursor=conect.cursor()
        
        cursor.execute("select id,name,email From users")
        result=cursor.fetchall()

        Users=[]
        for line in result:
            user=User(id=line[0],name=line[1],email=line[2])
            Users.append(user)

        cursor.close()
        conect.close()

        return Users
    def update(self,user):
        conect=create_connect()
        cursor=conect.cursor()
        
        sql = "UPDATE users SET name = %s, email = %s WHERE id = %s"
        values = (user.name, user.email, user.id)

        cursor.execute(sql, values)
        conect.commit()

        cursor.close()
        conect.close()

    
    def delete(self, user_id):
        connect = create_connect()
        cursor = connect.cursor()

        sql = "DELETE FROM users WHERE id = %s"
        cursor.execute(sql, (user_id,))

        connect.commit()

        cursor.close()
        connect.close()