from flask import Flask,render_template,redirect,session,request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash,check_password_hash
from werkzeug.utils import secure_filename
import os

app=Flask(__name__)

# FILE UPLOADING LOCATION
app.config["UPLOAD_FOLDER"]='static/teachers'
app.config["TT_FOLDER"]='static/T-T'

# DATABASES
app.config["SQLALCHEMY_DATABASE_URI"]='sqlite:///default.db'
app.config["SQLALCHEMY_BINDS"]={
   'admin': 'sqlite:///ADMIN.db',
   'holiday': 'sqlite:///holiday.db',
   'teachers': 'sqlite:///teachers.db',
   'time-table':'sqlite:///T-T.db',
   'students' : 'sqlite:///APPLYING-STUDENTS.db',
   'syllabus':'sqlite:///syllabus.db',
   'post'    : 'sqlite:///posts.db'
}

app.secret_key="TheIsNotastudentsagoodit%$koop09879878!@$HVFI"
db=SQLAlchemy(app)

# ---------------- MODELS ----------------
class POSTS(db.Model):
    __bind_key='post'
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    post=db.Column(db.String(200),nullable=False)

class ADMIN(db.Model):
    __bind_key='admin'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(200),nullable=False)
    password=db.Column(db.String(200),nullable=False)

class HOLIDAY(db.Model):
    __bind_key='holiday'
    id=db.Column(db.Integer,primary_key=True)
    text=db.Column(db.String(200),nullable=False)

class TEACHERS(db.Model):
    __bind_key='teachers'
    id=db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    image = db.Column(db.String(200), nullable=False)   

class TIMETABLE(db.Model):
    __bind_key='time-table'
    id=db.Column(db.Integer,primary_key=True)
    timetable=db.Column(db.String(200),nullable=False) 

class STUDENTS(db.Model):
    __bind_key='students'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(200),nullable=False)
    gender=db.Column(db.String(200),nullable=False)
    birth=db.Column(db.String(200),nullable=False)
    fathername=db.Column(db.String(200),nullable=False)
    aclass=db.Column(db.String(200),nullable=False)
    number=db.Column(db.String(200),nullable=False)
    email=db.Column(db.String(200),nullable=False)

class SYLLABUS(db.Model):
    __bind_key='syllabus'
    id=db.Column(db.Integer,primary_key=True)
    one=db.Column(db.String(200),nullable=False)
    two=db.Column(db.String(200),nullable=False)
    three=db.Column(db.String(200),nullable=False)
    four=db.Column(db.String(200),nullable=False)
    five=db.Column(db.String(200),nullable=False)
    six=db.Column(db.String(200),nullable=False)
    seven=db.Column(db.String(200),nullable=False)
    eight=db.Column(db.String(200),nullable=False)
    nine=db.Column(db.String(200),nullable=False)
    ten=db.Column(db.String(200),nullable=False)
    eleven=db.Column(db.String(200),nullable=False)
    tweleve=db.Column(db.String(200),nullable=False)    

# ---------------- ROUTES ----------------
@app.route("/",methods=["GET","POST"])
def home():
    timetable_list=TIMETABLE.query.all()
    holidayinfo=HOLIDAY.query.first()
    return render_template("index.html",timetable=timetable_list,holidayinfo=holidayinfo.text if holidayinfo else "NOT FOUND")

@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        name=request.form.get("name")
        password=request.form.get("password")
        admin = ADMIN.query.filter_by(name=name).first()
        if admin and check_password_hash(admin.password,password):
            session["ALREADY_LOGIN"]=True
            return redirect("/admin")  
    return render_template("login.html")

@app.route("/admin",methods=["GET","POST"])
def admin():
    if not session.get("ALREADY_LOGIN"):
        return redirect("/login")
    information_list=STUDENTS.query.all()
    return render_template("admin.html",information=information_list)

@app.route("/syllabus",methods=["GET","POST"])
def syllabus():
    syllabus_data=SYLLABUS.query.first()
    return render_template("syllabus.html",one=syllabus_data.one,two=syllabus_data.two,
                               three=syllabus_data.three,
                               four=syllabus_data.four,
                               five=syllabus_data.five,
                               six=syllabus_data.six,
                               seven=syllabus_data.seven,
                               eight=syllabus_data.eight,
                               nine=syllabus_data.nine,
                               ten=syllabus_data.ten,
                               eleven=syllabus_data.eleven,
                               twelve=syllabus_data.tweleve)

@app.route("/teachers",methods=["GET","POST"])
def teachers():
    teachers_list=TEACHERS.query.all()
    return render_template("teachers.html",teachers=teachers_list)

@app.route("/form",methods=["GET","POST"])
def form():
    s=""
    if request.method=="POST":
        information=STUDENTS(
            name=request.form.get("name"),
            gender=request.form.get("gender"),
            fathername=request.form.get("f-n"),
            aclass=request.form.get("class"),
            birth=request.form.get("birth"),
            number=request.form.get("number"),
            email=request.form.get("email")
        )
        db.session.add(information)
        db.session.commit()
        s="Admission information sent!"
    return render_template("form.html",s=s)

@app.route("/saveholiday",methods=["GET","POST"])
def saveholiday():
    if not session.get("ALREADY_LOGIN"):
        return redirect("/login")
    if request.method=="POST":
        text=request.form.get("holiday")
        holiday=HOLIDAY.query.first()
        if holiday:
            holiday.text=text
        else:
            holiday=HOLIDAY(text=text)
            db.session.add(holiday)
        db.session.commit()
        return redirect("/admin")

@app.route("/addteacher",methods=["GET","POST"])
def addteacher():
    if request.method=="POST":
        name=request.form.get("name")
        subject=request.form.get("subject")
        img=request.files.get("img")
        if img:
            filename=secure_filename(img.filename)
            img.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
            teacher=TEACHERS(name=name,subject=subject,image=filename)
            db.session.add(teacher)
            db.session.commit()
    return redirect("/teachers")

@app.route("/uploadtimetable",methods=["GET","POST"])  
def uploadtimetable():
    if request.method=="POST":
        timeTable=request.files.get("timetable")
        if timeTable:
            filename=secure_filename(timeTable.filename)
            timeTable.save(os.path.join(app.config["TT_FOLDER"],filename))
            timetabledata=TIMETABLE(timetable=filename)
            db.session.add(timetabledata)
            db.session.commit()
        return redirect("/")

@app.route("/addSyllabus",methods=["GET","POST"])
def addSyllabus():
    if request.method=="POST":
        one=request.form.get("one")
        two=request.form.get("two")
        three=request.form.get("three")
        four=request.form.get("four")
        five=request.form.get("five")
        six=request.form.get("six")
        seven=request.form.get("seven")
        eight=request.form.get("eight")
        nineth=request.form.get("nineth")
        matric=request.form.get("matric")
        oneyear=request.form.get("1styear")
        twoyear=request.form.get("2ndyear")
        syllabusalready=SYLLABUS.query.first()
        if syllabusalready:
            syllabusalready.one = one
            syllabusalready.two = two
            syllabusalready.three = three
            syllabusalready.four = four
            syllabusalready.five = five
            syllabusalready.six = six
            syllabusalready.seven = seven
            syllabusalready.eight = eight
            syllabusalready.nine = nineth
            syllabusalready.ten = matric
            syllabusalready.eleven = oneyear
            syllabusalready.tweleve = twoyear
        else:
            data=SYLLABUS(one=one,two=two,three=three,four=four,five=five,six=six,
                          seven=seven,eight=eight,nine=nineth,ten=matric,eleven=oneyear,tweleve=twoyear)
            db.session.add(data)
        db.session.commit()
    return redirect("/syllabus")

@app.route("/posts",methods=["GET","POST"])
def posts():
    posts=POSTS.query.all()
    return render_template("posts.html",posts=posts)

@app.route("/addpost",methods=["GET","POST"])
def addpost():
    if not session.get("ALREADY_LOGIN"):
        return redirect("/login")
    if request.method=="POST":
        title=request.form.get("title")
        post=request.form.get("post")
        data=POSTS(title=title,post=post)
        db.session.add(data)
        db.session.commit()
    return redirect("/posts") 

@app.route("/deletepost",methods=["GET","POST"])
def deletepost():
    if not session.get("ALREADY_LOGIN"):
        return redirect("/login")
    if request.method=="POST":
        title=request.form.get("title")
        post=POSTS.query.filter_by(title=title).first()
        if post:
            db.session.delete(post)
            db.session.commit()
    return redirect("/posts")

@app.route("/deletetimetable",methods=["GET","POST"])
def deletetimetable():
    if not session.get("ALREADY_LOGIN"):
        return redirect("/login")
    if request.method=="POST":
        timetables=TIMETABLE.query.all()
        for t in timetables:
            file_path=os.path.join(app.config["TT_FOLDER"],t.timetable)
            if os.path.exists(file_path):
                os.remove(file_path)
                db.session.delete(t) 
        db.session.commit()
    return redirect("/")         

@app.route("/deleteteacher",methods=["GET","POST"])
def deleteteacher():
    if not session.get("ALREADY_LOGIN"):
        return redirect("/login")
    if request.method=="POST": 
        name=request.form.get("name")
        subject=request.form.get("subject")
        teacher=TEACHERS.query.filter_by(name=name,subject=subject).first()
        if teacher:
            imgpath=os.path.join(app.config["UPLOAD_FOLDER"],teacher.image) 
            if os.path.exists(imgpath):
                os.remove(imgpath)
            db.session.delete(teacher)
    db.session.commit()
    return redirect("/teachers")  

# ---------------- RUN ----------------
if __name__=="__main__":
    with app.app_context():
        db.create_all()
        existing_admin=ADMIN.query.filter_by(name="RoyalManagerNothackerDontDisup").first()
        if not existing_admin:    
            admin=ADMIN(
                name="RoyalManagerNothackerDontDisup",
                password=generate_password_hash("AIZAZroyalDeveloperItisRoyalOwnerJustRoyalweb1239086^")
            ) 
            db.session.add(admin) 
            db.session.commit()   
    app.run(debug=True)
