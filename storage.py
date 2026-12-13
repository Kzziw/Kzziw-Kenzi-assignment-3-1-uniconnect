import sqlite3
import json
from models import Student, Professor, Course, Assignment
from university import UniversityManager

class Storage:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS state (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)')

    def save(self, manager, assignments):
        data = dict(users=[[u.id,u.name,type(u).__name__] for u in manager.users], courses=[[c.id,c.title,c.professor.id,c.credits,c.capacity] for c in manager.courses], enrollments=[[e.student.id,e.course.id,e.grade] for e in manager.enrollments], assignments=[[a.id,a.course.id,a.title,a.deadline.isoformat(),sorted(a.submissions)] for a in assignments])
        with self.db:
            self.db.execute('INSERT OR REPLACE INTO state VALUES (1, ?)', (json.dumps(data),))

    def load(self):
        row = self.db.execute('SELECT payload FROM state WHERE id=1').fetchone()
        m = UniversityManager()
        if not row:
            p = Professor('P001','Popławski Jakub'); m.add_user(p)
            for i,n in enumerate(['Kenzi Benyettou','Mickal Ruski','Ahmed Zabana'],1): m.add_user(Student(f'S{i:03}',n))
            for i,t in enumerate(['Programming Fundamentals','Computer Architecture','Mathematics'],1): m.add_course(Course(f'C{i:03}',t,p))
            for u in m.users:
                if isinstance(u,Student): m.enroll(u,'C001')
            m.assign_grade('S001','C001',4.5)
            return m, []
        d=json.loads(row[0]); users={}; courses={}
        for i,n,t in d['users']:
            users[i]=(Student if t=='Student' else Professor)(i,n); m.add_user(users[i])
        for i,t,p,cr,cap in d['courses']:
            courses[i]=Course(i,t,users[p],cr,cap); m.add_course(courses[i])
        for s,c,g in d['enrollments']:
            m.enroll(s,c)
            if g is not None: m.assign_grade(s,c,g)
        assignments=[]
        for i,c,t,deadline,subs in d['assignments']:
            a=Assignment(i,courses[c],t,deadline); a.submissions.update(subs); assignments.append(a)
        return m,assignments
