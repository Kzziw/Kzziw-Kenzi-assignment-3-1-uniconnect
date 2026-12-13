import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from pathlib import Path
from datetime import date
from models import Student, Professor, Course, Assignment
from storage import Storage

class App:
    def __init__(self, root, path=None):
        self.root=root; self.store=Storage(path or Path(__file__).with_name('uniconnect.db')); self.m,self.assignments=self.store.load()
        root.title('UniConnect | University Management'); root.geometry('1050x650'); root.configure(bg='#eef2f7')
        style=ttk.Style(); style.theme_use('clam'); style.configure('Treeview',rowheight=32,font=('Arial',11)); style.configure('Treeview.Heading',font=('Arial',11,'bold'))
        side=tk.Frame(root,bg='#14243c',width=210); side.pack(side='left',fill='y'); side.pack_propagate(False)
        tk.Label(side,text='UniConnect',font=('Arial',23,'bold'),bg='#14243c',fg='white').pack(pady=25)
        for page in ['Dashboard','Students','Professors','Courses','Enrollments','Assignments','Grades','Notifications']:
            tk.Button(side,text=page,anchor='w',font=('Arial',12),bg='#14243c',fg='white',activebackground='#304c72',activeforeground='white',bd=0,padx=22,pady=10,command=lambda p=page:self.show(p)).pack(fill='x')
        self.body=tk.Frame(root,bg='#eef2f7'); self.body.pack(side='left',fill='both',expand=True,padx=24,pady=24); self.show('Dashboard')

    def ask(self, fields):
        values=[]
        for f in fields:
            v=simpledialog.askstring('UniConnect',f,parent=self.root)
            if v is None: return None
            values.append(v.strip())
        return values

    def action(self, fields, fn):
        v=self.ask(fields)
        if v is None:return
        try:
            fn(*v); self.store.save(self.m,self.assignments); self.show(self.page)
        except (ValueError,TypeError,KeyError) as e: messagebox.showerror('Invalid operation',str(e),parent=self.root)

    def user(self,i): return next((u for u in self.m.users if u.id==i),None)
    def course(self,i):
        c=next((c for c in self.m.courses if c.id==i),None)
        if c is None: raise ValueError('Unknown course.')
        return c
    def add_assignment(self,i,c,t,d):
        if any(a.id==i for a in self.assignments): raise ValueError('Duplicate assignment ID.')
        self.assignments.append(Assignment(i,self.course(c),t,d))
    def submit(self,a,s):
        item=next((x for x in self.assignments if x.id==a),None)
        if item is None: raise ValueError('Unknown assignment.')
        item.submit(self.user(s),self.m)
    def button(self,text,fields,fn):
        ttk.Button(self.actions,text=text,command=lambda:self.action(fields,fn)).pack(side='left',padx=4)
    def table(self,columns,rows):
        search=tk.StringVar(); ttk.Entry(self.body,textvariable=search).pack(fill='x',pady=8)
        tree=ttk.Treeview(self.body,columns=columns,show='headings'); tree.pack(fill='both',expand=True)
        for c in columns: tree.heading(c,text=c); tree.column(c,width=110)
        def refresh(*args):
            tree.delete(*tree.get_children())
            for r in rows:
                if search.get().lower() in ' '.join(map(str,r)).lower():tree.insert('', 'end',values=r)
        search.trace_add('write',refresh);refresh()
    def show(self,page):
        self.page=page
        for w in self.body.winfo_children():w.destroy()
        tk.Label(self.body,text=page,font=('Arial',25,'bold'),bg='#eef2f7',fg='#14243c').pack(anchor='w')
        self.actions=tk.Frame(self.body,bg='#eef2f7');self.actions.pack(fill='x',pady=10)
        m=self.m; students=[u for u in m.users if isinstance(u,Student)]; professors=[u for u in m.users if isinstance(u,Professor)]
        if page=='Dashboard':
            cards=tk.Frame(self.body,bg='#eef2f7');cards.pack(fill='x')
            for label,n in [('Students',len(students)),('Professors',len(professors)),('Courses',len(m.courses)),('Enrollments',len(m.enrollments))]:
                f=tk.Frame(cards,bg='white',padx=15,pady=12);f.pack(side='left',expand=True,fill='x',padx=4);tk.Label(f,text=n,font=('Arial',25,'bold'),bg='white',fg='#14243c').pack();tk.Label(f,text=label,bg='white').pack()
            canvas=tk.Canvas(self.body,bg='white',height=210,highlightthickness=0);canvas.pack(fill='x',pady=15);canvas.create_text(15,18,text='Academic performance (0–5)',anchor='w',font=('Arial',12,'bold'))
            for i,u in enumerate(students[:6]):
                avg=m.average(u.id); y=45+i*25;canvas.create_text(12,y,text=u.name,anchor='w');canvas.create_rectangle(180,y-8,180+(avg or 0)*65,y+8,fill='#41658d',outline='');canvas.create_text(520,y,text=f'{avg:.2f}' if avg is not None else 'N/A',anchor='w')
            self.table(['ID','Student','ECTS'],[(u.id,u.name,m.earned_credits(u.id)) for u in students]);return
        if page in ('Students','Professors'):
            cls=Student if page=='Students' else Professor; self.button('Add '+cls.__name__,['ID','Full name'],lambda i,n:m.add_user(cls(i,n)));self.table(['ID','Name','Role'],[(u.id,u.name,u.display_info()) for u in m.users if isinstance(u,cls)])
        elif page=='Courses':
            self.button('Add course',['ID','Title','Professor ID','ECTS','Capacity'],lambda i,t,p,e,c:m.add_course(Course(i,t,self.user(p),int(e),int(c))));self.table(['ID','Title','Professor','ECTS','Capacity'],[(c.id,c.title,c.professor.name,c.credits,c.capacity) for c in m.courses])
        elif page=='Enrollments':
            self.button('Enroll by ID',['Student ID','Course ID'],m.enroll);self.button('Enroll by object',['Student ID','Course ID'],lambda s,c:m.enroll(self.user(s),c));self.button('Withdraw',['Student ID','Course ID'],m.withdraw);self.table(['Student','Course','Grade'],[(e.student.id,e.course.id,e.grade) for e in m.enrollments])
        elif page=='Grades':
            self.button('Set grade',['Student ID','Course ID','Grade (2–5)'],lambda s,c,g:m.assign_grade(s,c,float(g)));self.table(['Student','Course','Grade'],[(e.student.name,e.course.title,e.grade) for e in m.enrollments])
        elif page=='Assignments':
            self.button('Create assignment',['ID','Course ID','Title','Deadline YYYY-MM-DD'],self.add_assignment);self.button('Record submission',['Assignment ID','Student ID'],self.submit);self.table(['ID','Course','Title','Deadline','Submissions'],[(a.id,a.course.id,a.title,a.deadline,len(a.submissions)) for a in self.assignments])
        else:
            self.table(['Assignment','Deadline','Status'],[(a.title,a.deadline,'Overdue' if a.deadline<date.today() else 'Upcoming') for a in self.assignments])

if __name__=='__main__':
    root=tk.Tk();App(root);root.mainloop()
