from tkinter import*
from tkinter import ttk

def item():
    a=int(sp1box.get())
    b=int(sp2box.get())
    c=int(sp3box.get())
    p1=float(entr4.get())
    p2=float(entr5.get())
    p3=float(entr6.get())
    d=int(dentr.get())
    t=(a*p1)+(b*p2)+(c*p3)
    dis=t*(d/100)
    f=t-(dis)
    txt1.delete(0.0,END)
    txt2.delete(0.0,END)
    txtdis1.delete(0.0,END)
    
    txt2.insert(END,f)
    txt1.insert(END,t)
    txtdis1.insert(END,dis)
    
    
def clear():
     txt1.delete(0.0,END)
     txt2.delete(0.0,END)
     txtdis1.delete(0.0,END)
     dentr.delete(0,END)
     cb1.delete(0,END)
     cb2.delete(0,END)     
     cb3.delete(0,END)
     entr4.delete(0,END)
     entr5.delete(0,END)     
     entr6.delete(0,END)     
     sp1box.delete(0,END)
     sp2box.delete(0,END)
     sp3box.delete(0,END)
     entr7.delete(0,END)
     entr8.delete(0,END)
     entr9.delete(0,END)


     
def gbill():
     tb=Toplevel()
     tb.geometry("300x200")

def price():
    a=int(sp1box.get())
    b=int(sp2box.get())
    c=int(sp3box.get())
    p1=float(entr4.get())
    p2=float(entr5.get())
    p3=float(entr6.get())
    tp1=a*p1
    tp2=b*p2
    tp3=c*p3
    entr7.delete(0,END)
    entr7.insert(END,tp1)
    entr8.delete(0,END)
    entr8.insert(END,tp2)
    entr9.delete(0,END)
    entr9.insert(END,tp3)
    

def deprice():
    i1=cb1.get()
    i2=cb2.get()
    i3=cb3.get()

    if i1=="Eraser":
        entr4.delete(0,END)
        entr4.insert(0,15.00)
    if i1=="Pencil":
        entr4.delete(0,END)
        entr4.insert(0,20.00)        
    
    if i1=="CRBook":
        entr4.delete(0,END)
        entr4.insert(0,200.00)

    if i1=="NoteBook":
        entr4.delete(0,END)
        entr4.insert(0,150.00)





    if i2=="Eraser":
        entr5.delete(0,END)
        entr5.insert(0,15.00)
    if i2=="Pencil":
        entr5.delete(0,END)
        entr5.insert(0,20.00)        
    
    if i2=="CRBook":
        entr5.delete(0,END)
        entr5.insert(0,200.00)

    if i2=="NoteBook":
        entr5.delete(0,END)
        entr5.insert(0,150.00)


    if i3=="Eraser":
        entr6.delete(0,END)
        entr6.insert(0,15.00)
    if i3=="Pencil":
        entr6.delete(0,END)
        entr6.insert(0,20.00)        
    
    if i3=="CRBook":
        entr6.delete(0,END)
        entr6.insert(0,200.00)

    if i3=="NoteBook":
        entr6.delete(0,END)
        entr6.insert(0,150.00)


def rd():
    pass

        
win=Tk()
win.title("Bill")
win.geometry("915x680")
win.resizable(1,1)
dic={"padx":10,"pady":10}

mframe=Frame(win,bd=8,width=560,height=3400,bg="tomato",relief=RIDGE)
mframe.grid()


rframe=Frame(mframe,width=300,height=370,relief=RIDGE)
rframe.grid(column=1,row=0)

rtframe=Frame(rframe,bd=5,width=150,height=50,relief=RIDGE,bg="tomato")
rtframe.grid(column=0,row=0)

rbframe=Frame(rframe,bd=5,width=200,height=50,relief=RIDGE,bg="tomato")
rbframe.grid(column=0,row=1)



rbtn1=Radiobutton(rbframe,text="       Debit Card       ",font="impact 12",bg="indianred",value=1,command=rd)
rbtn1.grid(column=0,row=0,**dic)

rbtn2=Radiobutton(rbframe,text="      Credit Card      ",font="impact 12",bg="indianred",value=2,command=rd)
rbtn2.grid(column=0,row=1,**dic)

rbtn3=Radiobutton(rbframe,text="      Bank Pyment      ",font="impact 12",bg="indianred",value=3,command=rd)
rbtn3.grid(column=0,row=2,**dic)

rbtn4=Radiobutton(rbframe,text="   cash on delivery   ",font="impact 12",bg="indianred",value=4,command=rd)
rbtn4.grid(column=0,row=3,**dic)



lframe=Frame(mframe,width=450,height=370,relief=RIDGE)
lframe.grid(column=0,row=0)

ltframe=Frame(lframe,bd=5,width=460,height=370,bg="cadet blue",relief=RIDGE)
ltframe.grid(column=0,row=0)

lbframe=Frame(lframe,bd=5,width=500,height=260,bg="#459945",relief=RIDGE)
lbframe.grid(column=0,row=1)

Label(ltframe,text="                 ABC Stores                  "\
      ,font="impact 20",fg="black",bg="sky blue")\
        .grid(row=0,column=0,columnspan=5,**dic,sticky=N)







lb4=Label(ltframe,text="No.",font="impact 15",**dic,bg="lightseagreen")
lb4.grid(row=1,column=0)
lb1=Label(ltframe,text="Item 1  :",font="impact 15",**dic,bg="cadet blue")
lb1.grid(row=2,column=0,sticky=W)
lb2=Label(ltframe,text="Item 2  :",font="impact 15",**dic,bg="cadet blue")
lb2.grid(row=3,column=0,sticky=W)
lb3=Label(ltframe,text="Item 3  :",font="impact 15",**dic,bg="cadet blue")
lb3.grid(row=4,column=0,sticky=W)



items=["Eraser","Pencil","CRBook","NoteBook"]

lb4=Label(ltframe,text="Items",font="impact 15",**dic,bg="lightseagreen")
lb4.grid(row=1,column=1)
cb1=ttk.Combobox(ltframe,font="none 25",width="10",values=items)
cb1.grid(row=2,column=1,**dic,sticky=W)
cb2=ttk.Combobox(ltframe,font="none 25",width="10",values=items)
cb2.grid(row=3,column=1,**dic,sticky=W)
cb3=ttk.Combobox(ltframe,font="none 25",width="10",values=items)
cb3.grid(row=4,column=1,**dic,sticky=W)


lb5=Label(ltframe,text="Qt",font="impact 15",**dic,bg="lightseagreen")
lb5.grid(row=1,column=2,**dic)
sp1box=Spinbox(ltframe,font="none 25",width="2",from_=1,to=12)
sp1box.grid(row=2,column=2,**dic)
sp2box=Spinbox(ltframe,font="none 25",width="2",from_=1,to=12)
sp2box.grid(row=3,column=2,**dic)
sp3box=Spinbox(ltframe,font="none 25",width="2",from_=1,to=12)
sp3box.grid(row=4,column=2,**dic)



btnpr4=Button(ltframe,text="Default_Price",font="impact 15",**dic,bg="lightseagreen",command=deprice)
btnpr4.grid(row=1,column=3,**dic)


btnpr5=Button(ltframe,text="Total_Price",font="impact 15",**dic,bg="lightseagreen",command=price)
btnpr5.grid(row=1,column=4,**dic)


entr4=Entry(ltframe,font="none 25",fg="black",bg="white",width="5")
entr4.grid(row=2,column=3,**dic,sticky=W)
entr5=Entry(ltframe,font="none 25",fg="black",bg="white",width="5")
entr5.grid(row=3,column=3,**dic,sticky=W)
entr6=Entry(ltframe,font="none 25",fg="black",bg="white",width="5")
entr6.grid(row=4,column=3,**dic,sticky=W)

entr7=Entry(ltframe,font="none 25",fg="black",bg="white",width="5")
entr7.grid(row=2,column=4,**dic,sticky=W)
entr8=Entry(ltframe,font="none 25",fg="black",bg="white",width="5")
entr8.grid(row=3,column=4,**dic,sticky=W)
entr9=Entry(ltframe,font="none 25",fg="black",bg="white",width="5")
entr9.grid(row=4,column=4,**dic,sticky=W)


lbdc=Label(ltframe,text="Discount %",font="impact 15",width="15",height="1",bg="lightseagreen")
lbdc.grid(row=5,column=1,sticky=E,**dic)

dentr=Entry(ltframe,font="none 25",fg="black",bg="white",width="3")
dentr.grid(row=5,column=2,**dic,sticky=W)





Label(lbframe,text="                                                          Bill Menu                                                        "\
      ,font="impact 20",fg="black",bg="lawngreen")\
        .grid(row=0,column=0,columnspan=2,**dic,sticky=N)



lbta=Label(lbframe,text="Total Amount",font="impact 15",width="11",height="1",bg="limegreen")
lbta.grid(row=2,column=0,sticky=E,**dic)

txt1=Text(lbframe,font="none 25",fg="black",bg="white",width="10",height="1")
txt1.grid(row=2,column=1,**dic,sticky=W)

lbdis=Label(lbframe,text="discount",font="impact 15",width="11",height="1",bg="limegreen")
lbdis.grid(row=3,column=0,sticky=E,**dic)

txtdis1=Text(lbframe,font="none 25",fg="black",bg="white",width="10",height="1")
txtdis1.grid(row=3,column=1,**dic,sticky=W)


lbp=Label(lbframe,text="Payment",font="impact 15",width="10",height="1",bg="limegreen")
lbp.grid(row=4,column=0,sticky=E,**dic)

txt2=Text(lbframe,font="none 25",fg="black",bg="white",width="10",height="1")
txt2.grid(row=4,column=1,**dic,sticky=W)

btncl=Button(rtframe,text="      Clear      ",font="impact 20",bg="indianred",height=1,command=clear)
btncl.grid(row=2,column=0,**dic)

btnti=Button(rtframe,text="     Calculate     ",font="impact 15",**dic,command=item,bg="indianred")
btnti.grid(row=0,column=0,sticky=W,**dic)
 
btnp=Button(rtframe,text="         Print         ",font="impact 15",**dic,command=gbill,bg="indianred")
btnp.grid(row=1,column=0,**dic)







win.mainloop()
