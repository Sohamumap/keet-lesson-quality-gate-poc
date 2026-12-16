import json
from gate import check_course
r = check_course(json.load(open("data/course.json")))
for l in r["lessons"]:
    print(("OK   " if not l["issues"] else "FIX  ") + l["title"])
    for i in l["issues"]:
        print("     -", i)
print("\nCourse ready to publish:", r["pass"])
