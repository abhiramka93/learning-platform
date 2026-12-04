from flask import Flask, render_template ,request
import sqlite3
app = Flask(__name__)
database=[
    {
        "id": 1,
        "student_name": "Amar",
        "avatar": "https://plus.unsplash.com/premium_vector-1719858611039-66c134efa74d?q=80&w=580&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
        "course": "Web Development Bootcamp",
        "rating": 5,
        "review_text": "This course was phenomenal! The explanations of HTML and CSS were clear, and the projects helped build my confidence."
    },
    {
        "id": 2,
        "student_name": "AbuHaris",
        "avatar": "https://plus.unsplash.com/premium_vector-1727955579176-073f1c85dcda?q=80&w=580&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
        "course": "Python for Data Science",
        "rating": 4,
        "review_text": "Great pacing and solid examples. I wish there were a few more exercises on backend integration, but overall highly recommended."
    },
    {
        "id": 3,
        "student_name": "Akhil",
        "avatar": "https://images.unsplash.com/vector-1749124647885-49713a8d2750?q=80&w=580&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",
        "course": "UI/UX Design Fundamentals",
        "rating": 5,
        "review_text": "Absolutely loved it. The section on responsive layouts changed how I approach frontend design completely."
    }
]
@app.route("/", methods=["GET"])
def home():
    return{"message": "Welcome to the LMS API!"}

@app.route("/review", methods=["GET"])
def review():
    return render_template("review.html",reviews=database)

@app.route("/admin", methods=["GET"])
def admin():
    return render_template("admin.html",reviews=database)

@app.route("/submit_form", methods=["POST"])
def submit_form():
    file =request.files.get("file")
    file.save("./uploads"+file.filename)
    print(request.form)
    return{"msg": request.form} 

@app.route("/user-reg/<uid>",methods=["POST","GET"])
def user_reg(uid):
    for user in database:
       profile= str(user["id"])
       print(profile)
       
       if profile == uid:
         return {"message":"user", "data":user}
    return"User not found"
@app.route("/user-reg",methods=["POST","GET"],endpoint="hello")
def user_reg():# change functon name , the endpoint must be unique
    return database
print(app.view_functions)
print(app.url_map)

          
    
#print(globals)
if __name__ == "__main__":
    app.run(debug=True,use_reloader=True)