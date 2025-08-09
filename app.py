from flask import Flask, render_template
app=Flask(__name__)
@app.route('/')
def hello() :
    stuednt  = {
        "name" : "mustafa",
        "age" : 19 ,
        "GPA" : 3.75 ,
        "DEP" : "CIE"
    }
    return render_template('index.html',student=stuednt)
if __name__=='__main__' :
    app.run(debug=True)
    