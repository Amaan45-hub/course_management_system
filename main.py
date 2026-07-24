from fastapi import FastAPI
app=FastAPI(title = "Course Management System")
@app.get("/home")
def home():
    return {"message":"this is home page" }
@app.get("/contact")
def contact():
    return {"message":"this is contact page of our fastAPI application" }
l=[]
##get
@app.get("/courses")
def courses():
    return {"message":"the following are the courses available","courses":l}
@app.post("/add_course/{course_name}")
def add_course(course_name:str):
    l.append(course_name)
    return {"message": f"course added: {course_name}"}
@app.put("/update_course/{old_course_name}/{new_course_name}")
def update_course(old_course_name:str,new_course_name:str):
    if old_course_name in l:
        index =l.index(old_course_name)
        l[index]=new_course_name
        return {"message": f"course updated: {old_course_name} to {new_course_name}"}
    else:
        return {"message": f"course not found: {old_course_name}"}
    ## delete
@app.delete("/delete_course/{course_name}")
def delete_course(course_name: str):
    if course_name in l:
        l.remove(course_name)
        return{"message": f"Course deleted: {course_name}"}
    else:
        return{"message": f"Course not found: {course_name}"}