from flask import Flask, render_template, flash, request, session, send_file
from flask import render_template, redirect, url_for, request
# from wtforms import Form, TextField, TextAreaField, validators, StringField, SubmitField


import mysql.connector
import pickle

import mysql.connector

import numpy as np
app = Flask(__name__)
app.config['DEBUG']
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'


@app.route("/")
def homepage():
    return render_template('index.html')


@app.route("/AdminLogin")
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route("/NewOfficer")
def NewOfficer():
    return render_template('NewOfficer.html')


@app.route("/OfficerLogin")
def OfficerLogin():
    return render_template('OfficerLogin.html')


@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    error = None
    if request.method == 'POST':
        if request.form['uname'] == 'admin' and request.form['password'] == 'admin':
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb ")
            data = cur.fetchall()
            return render_template('AdminHome.html', data=data)


        else:
            flash("Username Or Password Incorrect!")
            return render_template('AdminLogin.html')


@app.route("/AdminHome")
def AdminHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()
    return render_template('AdminHome.html', data=data)


@app.route("/FirInfo")
def FirInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM firtb ")
    data = cur.fetchall()
    return render_template('AFirInfo.html', data=data)


@app.route("/newofficer", methods=['GET', 'POST'])
def newofficer():
    if request.method == 'POST':
        name1 = request.form['name']
        email = request.form['email']
        pnumber = request.form['phone']
        address = request.form['address']
        des = request.form['des']
        sno = request.form['sno']
        uname = request.form['uname']
        password = request.form['psw']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES ('','" + name1 + "','" + pnumber + "','" + email + "','" + address + "','" + des + "','" + sno + "','" + uname + "','" + password + "')")
        conn.commit()
        conn.close()
        # return 'file register successfully'
        flash('Office Info Save successfully')

    return render_template('NewOfficer.html')


@app.route("/oflogin", methods=['GET', 'POST'])
def oflogin():
    error = None
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['oname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where username='" + username + "' and Password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            flash('Username or Password is wrong')
            return render_template('OfficerLogin.html')
        else:
            session['sno'] = data[6]

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where username='" + username + "' and Password='" + password + "'")
            data = cur.fetchall()

            return render_template('OfficerHome.html', data=data)


@app.route("/NewFIR")
def NewFIR():
    sno = session['sno']
    return render_template('NewFIR.html', sno=sno)



@app.route("/Predict")
def Predict():

    return render_template('NewQueryReg.html')
@app.route("/NewComplaint")
def NewComplaint():
    sno = session['sno']
    return render_template('NewComplaint.html', sno=sno)


@app.route("/NewEvidence")
def NewEvidence():
    sno = session['sno']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT FIRNumber FROM firtb  ")
    data = cur.fetchall()

    return render_template('NewEvidence.html', data=data,sno=sno)


@app.route("/OfficerHome")
def OfficerHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where Username='" + session['oname'] + "' ")
    data = cur.fetchall()
    return render_template('OfficerHome.html', data=data)


@app.route("/newfir", methods=['GET', 'POST'])
def newfir():
    if request.method == 'POST':
        oname = session['oname']
        sno = session['sno']
        fno = request.form['fno']
        date = request.form['date']
        appli = request.form['appli']
        aadd = request.form['aadd']
        res = request.form['res']
        info = request.form['info']
        section =request.form['section']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO firtb VALUES ('','" + oname + "','" + sno + "','" + fno + "','" + date + "','" + appli + "','" + aadd + "','" + res + "','" + info + "','"+ section +"')")
        conn.commit()
        conn.close()
        # return 'file register successfully'
        flash('FIR Info Save successfully')

    return render_template('NewFIR.html')


@app.route("/newcomplaint", methods=['GET', 'POST'])
def newcomplaint():
    if request.method == 'POST':
        oname = session['oname']
        sno = session['sno']
        date = request.form['date']
        appli = request.form['appli']
        aadd = request.form['aadd']
        res = request.form['res']
        info = request.form['info']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO crimetb VALUES ('','" + oname + "','" + sno + "','" + date + "','" + appli + "','" + aadd + "','" + res + "','" + info + "')")
        conn.commit()
        conn.close()
        flash('New Complaint Info Save successfully')

    return render_template('NewComplaint.html')


@app.route("/newquery", methods=['GET', 'POST'])
def newquery():
    if request.method == 'POST':

        t1 = request.form['t1']
        t2 = request.form['t2']
        t3 = request.form['t3']
        t4 = request.form['t4']
        t5 = request.form['t5']
        t6 = request.form['t6']
        t7 = request.form['t7']

        filename2 = "Model/Crime-prediction-rfc-model.pkl"
        classifier2 = pickle.load(open(filename2, 'rb'))

        data = np.array([[t1, t2, t3, t4, t5, t6, t7]])
        my_prediction = classifier2.predict(data)
        print(my_prediction[0])
        section = ''

        if (my_prediction) == 0:
            Predict = 'Murder'
            section = 'Section 307 in The Indian Penal Code'

        elif (my_prediction == 1):
            Predict = 'violence'
            section = "Section 326 of the Indian Penal Code"
        elif (my_prediction == 2):
            Predict = 'ChildAbusing'
            section = "POCSO Act punishment is even stricter"
        elif (my_prediction == 3):
            Predict = 'Offence Against a Person'
            section = "Section 228A in The Indian Penal Code"

        elif (my_prediction == 4):
            Predict = 'Mischief'
            section = "Mischief under Section 425 of IPC covers all those acts that cause any damage or destruction to the property resulting in any wrongful loss or damage"

        elif (my_prediction == 5):
            Predict = 'TheftVehicle'
            section = 'Section 378, Indian Penal Code, 1860'
        elif (my_prediction == 6):
            Predict = 'Accident'
            section = 'Section 80 in The Indian Penal Code'

        return render_template('NewQueryReg.html', Predict=Predict, section=section)




@app.route("/newEvidence", methods=['GET', 'POST'])
def newEvidence():
    if request.method == 'POST':
        import random
        file = request.files['file']
        fnew = random.randint(1111, 9999)
        savename = str(fnew) + ".png"
        file.save("static/upload/" + savename)

        oname = session['oname']
        sno = session['sno']
        fir = request.form['fir']
        date = request.form['date']

        ename = request.form['ename']
        location = request.form['location']
        info = request.form['info']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO evidancetb VALUES ('','" + oname + "','" + sno + "','" + fir + "','" + date + "','" + ename + "','" + location + "','" + info + "','"+ savename +"')")
        conn.commit()
        conn.close()
        flash('New Evidence Info Save successfully')

    return render_template('NewEvidence.html')


@app.route("/OFIRInfo")
def OFIRInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM firtb where OfficerName='" + session['oname'] + "' ")
    data = cur.fetchall()
    return render_template('OFIRInfo.html', data=data)



@app.route("/ComplaintInfo")
def ComplaintInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM crimetb where OfficerName='" + session['oname'] + "' ")
    data = cur.fetchall()
    return render_template('ComplaintInfo.html', data=data)


@app.route("/EvidenceInfo")
def EvidenceInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM evidancetb where OfficerName='" + session['oname'] + "' ")
    data = cur.fetchall()
    return render_template('EvidenceInfo.html', data=data)


@app.route("/AComplaintInfo")
def AComplaintInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM crimetb ")
    data = cur.fetchall()
    return render_template('AComplaintInfo.html', data=data)


@app.route("/AEvidenceInfo")
def AEvidenceInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM evidancetb ")
    data = cur.fetchall()
    return render_template('AEvidenceInfo.html', data=data)


@app.route("/CaseHistory")
def CaseHistory():

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
    cur = conn.cursor()
    cur.execute("SELECT FIRNumber FROM firtb  ")
    data3 = cur.fetchall()

    return render_template('CaseHistory.html', data3=data3)


@app.route("/search", methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        fir = request.form['fir']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM firtb where FIRNumber='" + fir + "' ")
        data = cur.fetchall()

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1onlinecrimedb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM evidancetb where FIRNumber='" + fir + "' ")
        data1 = cur.fetchall()


        return render_template('CaseHistory.html', data=data,data1=data1)






if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)
