
import csv
import random 

#fonction et importation des notes

def vrai_note(note:str):
    
    note2=note.split('/')
    m=float(note2[0].replace(',','.'))
    if note2[1]!=20:
        q=20/int(note2[1])
        m=round(m*q,3)
    return m
def coeff(c:str):
    return float(c.replace(',','.'))
table_notes = []
with open( 'Pronote.csv' , "r", newline ="", encoding ="utf -8-sig" ) as csvfile :
    lecteur = csv.DictReader( csvfile , delimiter =";")
    for notes in lecteur :
        if notes['notes']!='':
            table_notes.append ({'matiere' : notes['matiere'],'notes' : vrai_note(notes['notes']),'coef':coeff(notes['coef'])})

def moyenne_matiere (table:list,matieres:str):
    notes=[(x['notes'],x['coef']) for x in table if x['matiere']==matieres]
    return sum(map(lambda x:x[0]*x[1],notes))/sum(map(lambda x:x[1],notes))
print(moyenne_matiere(table_notes,'S-MATH'))
matieres=['ANGL','EPS','EMC','ES-PC','ES-SVT','ES-MATH','ESPA','H-G','PHILO','S-MATH','NSI-P','NSI-C','MATHEXP']
moyenne_gene=[]
for m in matieres:
    moyenne_gene.append((m,round(moyenne_matiere(table_notes,m),3)))
a=0
moy_matiere=[x[1] for x in moyenne_gene]
print(moy_matiere)
for i in moyenne_gene:
        a+=i[1]
moy_g=a/len(moyenne_gene)
print(moy_g)
from tkinter import ttk
import tkinter as tk
#creer une premier fenetre

window=tk.Tk()

#personnaliser la fenetre 

window.title("CalNote Beta")
window.geometry('1200x600')
window.resizable(False, False)

# Création du notebook

notebook = ttk.Notebook(window)
notebook.pack(pady=10, expand=True, fill="both")

# Création des onglets

General = ttk.Frame(notebook)
N_note = ttk.Frame(notebook)
Base_de_donnée = ttk.Frame(notebook)
Matrice = ttk.Frame(notebook)
notebook.add(General, text="Menu")
notebook.add(N_note, text="N_Note")
notebook.add(Base_de_donnée, text="Base de Données")
notebook.add(Matrice, text="Matrice")

#premiers widget Graphique

lf = ttk.LabelFrame(General, text="Moyenne et Graphique")
lf.pack(pady=10,fill="both")
start=ttk.Label(lf,text="Moyenne general:")
m_g=tk.DoubleVar(value=round(moy_g,3))
Change=ttk.Label(lf,text="Moyenne general de la Classe:")
start.grid(row=0,column=0,pady=10,sticky='w')
ttk.Entry(lf,textvariable=m_g).grid(row=0,column=1,sticky='e')
Change.grid(row=1,column=0,pady=10,sticky='e')

#deuxieme widget Moyenne par Matieres

lg = ttk.LabelFrame(General, text="Matieres")
lg.pack(pady=10,fill="both")
for i in range(0,28,2):
    lg.columnconfigure(i,weight=5,uniform='cols')
    ttk.Separator(lg,orient='vertical').grid(row=0,column=i+1,rowspan=4,sticky='ns')
matiere=['X','ANGL','EPS','EMC','ES-PC','ES-SVT','ES-MATH','ESPA','HG','PHILO','S-MATH','NSI-P','NSI-C','MATHEXP']
for i in range(len(matiere)):
    matiere[i]=ttk.Label(lg,text=matiere[i])
    matiere[i].grid(row=0,column=2*i,pady=5)
moy=ttk.Label(lg,text='M_Gene')
ttk.Separator(lg,orient='horizontal').grid(row=1,column=0,columnspan=30,sticky='we')
moy.grid(row=2,column=0,pady=5)
note_m=[]
for i in range(13):
    notep=tk.DoubleVar(value=moy_matiere[i])
    note_m.append(notep)
    ttk.Entry(lg,textvariable=note_m[i]).grid(row=2,column=2+2*i,sticky='we')

#premier widget ,diagrame araignée
import math

feuille = tk.Canvas(lf, width=300, height=300,background='white')
feuille.grid(row=0,column=2,sticky='e')
teta=0
x1=0
y1=0
pointx=[]
pointy=[]
pointx1=[]
pointy1=[]
for i in range(len(matieres)):
    teta=math.pi/4 - i*(2*math.pi/len(matieres))
    x1=100*math.cos(teta)+150
    y1=100*math.sin(teta)+150
    pointx1.append(x1)
    pointy1.append(y1)
    x3=120*math.cos(teta)+150
    y3=120*math.sin(teta)+150
    feuille.create_text(x3,y3,text=matieres[i])
    valeur=note_m[i].get()
    r=100*(valeur/20)
    x2=r*math.cos(teta)+150
    y2=r*math.sin(teta)+150
    pointx.append(x2)
    pointy.append(y2)
    feuille.create_oval(x2,y2,x2,y2,outline='blue')
c=zip(pointx,pointy)
feuille.create_polygon(tuple(c),outline='lightblue',width=2)
for i in range(len(matieres)):
    feuille.create_line(150,150,pointx1[i],pointy1[i],fill='lightgrey')
feuille.create_oval(50,50,250,250,outline='grey')
for i in range(5):
    feuille.create_oval((50+25*i),(50+25*i),(250-25*i),(250-25*i),outline='lightgrey')
    
#afficher

#premier widget ,diagrame batton

feuille2 = tk.Canvas(lf, width=450, height=220, bg="white")
feuille2.grid(row=0,column=3,sticky='e')
matieres=['ANGL','EPS','EMC','ES-PC','ES-SVT','ES-MATH','ESPA','H-G','PHILO','S-MATH','NSI-P','NSI-C','MATHEXP']
note=[15.75, 11.0, 15.0, 18.5, 13.0, 14.75, 9.727, 10.75, 14.0, 15.083, 16.269, 17.3, 17.25]
couleur = [
    "navy",
    "firebrick",
    "forest green",
    "chocolate",
    "dark violet",
    "teal",
    "dark slate blue",  
    "maroon",           
    "dark olive green", 
    "steel blue",        
    "sienna",            
    "indigo",            
    "dark goldenrod",   
]
feuille2.create_line(40,10,40,190)
feuille2.create_line(40,190,430,190)
for i in range(4):
    y=46+i*36
    feuille2.create_oval(38,y,38,y,fill='blue')
    n=20-i*5
    feuille2.create_text(20,y,text=str(n),)
    feuille2.create_line(40,y,430,y,fill='lightgrey')
d=[]
for y in range(13):
    x=40+y*(380/13)
    feuille2.create_oval(x,192,x,192,fill='blue')
    d.append(x)

distance=d[1]-d[0]
for x in range(13):
    x1=d[x]+(distance/3)
    x2=x1+(distance/3)
    y2=(144/20)*note[x]
    feuille2.create_rectangle(x1,190-y2,x2,190,fill=couleur[x])  

feuille3 = tk.Canvas(lf, width=80, height=220, bg="white")
feuille3.grid(row=0,column=4,sticky='e')
for i in range(len(couleur)):
    y=10+i*(200/13)
    feuille3.create_text(30,y,text=matieres[i],font=("Segoe UI", 7))
    feuille3.create_rectangle(58,y+5,65,y-5,fill=couleur[i])

#bouton des graphique

feuille_=tk.BooleanVar(value=True)
feuille2_=tk.BooleanVar(value=True)

def clear():
    if feuille_.get()==True:
        feuille.grid_forget()
        feuille_.set(False)

    else:
        feuille.grid(row=0,column=2,sticky='e')
        feuille_.set(True)
   
def clear2():
    if feuille2_.get()==True:
        feuille2.grid_forget()
        feuille3.grid_forget()
        feuille2_.set(False)
  
    else:
        feuille2.grid(row=0,column=3,sticky='e')
        feuille3.grid(row=0,column=4,sticky='e')
        feuille2_.set(True)
        
            
tk.Button(lf, text="Graphique", command=clear).grid(row=1, column=2)
tk.Button(lf, text="Graphique", command=clear2).grid(row=1, column=3)

#widget dans N_note

def valider(P):

    reste = P.replace(',', '', 1)

    # 1. Format : des chiffres et au maximum une virgule
    if reste != '' and not reste.isdecimal():
        return False

    # 2. Saisie pas encore convertible en nombre
    if P == '' or P == ',':
        return True

    # 3. Limite
    return float(P.replace(',', '.')) <= 20

def valider2(P):
    
    reste = P.replace(',', '', 1)

    reste2=P.replace('.','',1)

    # 1. Format : des chiffres et au maximum une virgule
    if reste2 != '' and not reste2.isdecimal():
        return False
    if reste != '' and not reste.isdecimal():
        return False

    # 2. Saisie pas encore convertible en nombre
    if P == '' or P == ',' or P=='.':
        return True

    # 3. Limite
    return float(P.replace(',', '.')) <= 5

lf = ttk.LabelFrame(N_note, text="Nouvelle note")
lf.pack(pady=10,anchor='center')

lf_matiere=ttk.Label(lf,text='matiere:').grid(row=0,column=0)
lf_mat=ttk.Combobox(lf,values=matieres).grid(row=1,column=0)

lf_moy=ttk.Label(lf,text='Moyenne visé:').grid(row=0,column=1)
lf_mo=ttk.Entry(lf,width=30,validate='key',validatecommand=(lf.register(valider),"%P")).grid(row=1,column=1)

lf_coef=ttk.Label(lf,text='coefficient:').grid(row=0,column=2)
lf_co=ttk.Entry(lf,width=30,validate='key',validatecommand=(lf.register(valider2),"%P")).grid(row=1,column=2)


Cal=ttk.Button(lf,text='Calculer').grid(row=2,column=0)

nouvelle=ttk.Label(lf,text='nouvelle note:',width=20).grid(row=3,column=0)

window.mainloop()