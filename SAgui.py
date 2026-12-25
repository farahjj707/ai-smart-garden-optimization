import tkinter as tk
from tkinter import ttk
import random
from sa import SA
import matplotlib.pyplot as plt

def open_garden(perceptron):

    win = tk.Toplevel()
    win.title("Garden SA")

    plants = []
    selected = []

    
    canvas = tk.Canvas(win, width=400, height=400, bg="brown")
    canvas.grid(row=0, column=0, rowspan=4, padx=5, pady=5)

    info = tk.Label(win, text="")
    info.grid(row=4, column=0)

    
    panel = tk.Frame(win)
    panel.grid(row=0, column=1, sticky="n")

    tk.Label(panel, text="Moisture").pack()
    e_m = tk.Entry(panel); e_m.pack()

    tk.Label(panel, text="Last Watered").pack()
    e_l = tk.Entry(panel); e_l.pack()

    tk.Label(panel, text="Type").pack()
    type_var = tk.StringVar(value="0")
    ttk.Combobox(panel, textvariable=type_var,
                 values=["0","1","2"], width=5).pack()

   
    tk.Label(panel, text="Max Temp").pack()
    e_temp = tk.Entry(panel)
    e_temp.insert(0, "1000")
    e_temp.pack()

    tk.Label(panel, text="Cooling Rate").pack()
    cool_var = tk.StringVar(value="0.995")
    ttk.Combobox(panel, textvariable=cool_var,
                 values=["0.999","0.995","0.990","0.980"]).pack()
    
    tk.Label(panel, text="Number of Plants ").pack()
    e_num = tk.Entry(panel)
    e_num.pack() 

    sel_lbl = tk.Label(panel, text="Selected: none", fg="blue")
    sel_lbl.pack(pady=5)

    
    log = tk.Text(win, width=45, height=10)
    log.grid(row=1, column=1)

    

    def draw(p):
        if p['needs_water']:
            color = "red"
        elif p['type'] == 0:
            color = "darkgreen"
        elif p['type'] == 1:
            color = "pink"
        else:
            color = "lightgreen"

        canvas.create_oval(p['x']-10, p['y']-10,
                           p['x']+10, p['y']+10,
                           fill=color, tags=f"p{p['id']}")
        
        canvas.create_text(p['x'], p['y'],
                   text=str(p['id']),
                   fill="white",
                   font=("Arial", 10, "bold"),
                   tags=f"t{p['id']}")

    def find(x,y):
        for p in plants:
            if ((p['x']-x)**2+(p['y']-y)**2)**0.5 < 10:
                return p
        return None

    
    def hover(e):
        p = find(e.x, e.y)
        if p:
            info.config(
                text=f"ID:{p['id']} M:{p['moisture']} L:{p['last']} T:{p['type']} W:{p['needs_water']}"
            )
        else:
            info.config(text="")

    canvas.bind("<Motion>", hover)

   
    def toggle(p):
        if p in selected:
            selected.remove(p)
            canvas.delete(f"s{p['id']}")
        else:
            selected.append(p)
            canvas.create_oval(p['x']-14, p['y']-14,
                               p['x']+14, p['y']+14,
                               outline="blue", width=2,
                               tags=f"s{p['id']}")

        if selected:
            sel_lbl.config(text="Selected: " + ",".join(str(x['id']) for x in selected))
        else:
            sel_lbl.config(text="Selected: none")

    
    def click(e):
        p = find(e.x, e.y)

        
        if p:
            
            return

        
        try:
            m = int(e_m.get())
            l = int(e_l.get())
            t = int(type_var.get())
        except:
            return

        needs = perceptron.predict(m, l, t)

        new = {
            'id': len(plants),
            'x': e.x, 'y': e.y,
            'moisture': m,
            'last': l,
            'type': t,
            'needs_water': needs
        }

        plants.append(new)
        draw(new)

    canvas.bind("<Button-1>", click)

    
    def run():
     log.delete(1.0, tk.END)

     if len(plants) < 2:
         log.insert(tk.END, "Add at least 2 plants\n")
         return

     try:
          temp = int(e_temp.get())
          cool = float(cool_var.get())
          num = int(e_num.get())

     except:
         log.insert(tk.END, "Invalid inputs\n")
         return
     
     if num < 1 or num > len(plants):
           log.insert(tk.END, "Choose between 1 and the number of plants\n")
           return
              
     start = random.sample(plants, num)

     try:
         best, cost, hist = SA(start, plants, temp, cool)
     except ValueError as exc:
         log.insert(tk.END, str(exc) + "\n")
         return
         
    
     
     
     

    

    #  to show 10 step of how the sa worked
     total = len(hist)
     picks = [hist[int(i * total / 10)] for i in range(min(10, total))] 

     for i, h in enumerate(picks):
            curr = "→".join(str(p) for p in h['order'])
            log.insert(tk.END, f"Step {i+1}\n")
            log.insert(tk.END, f"  Current cost: {h['current_cost']}\n")
            log.insert(tk.END, f"  next cost  : {h['next_cost']}\n")
            
            log.insert(tk.END, f"  [{curr}]\n")
            log.insert(tk.END, f"  {h['note']}\n")
            log.insert(tk.END, "─"*30 + "\n")

     best_str = " ".join(str(p['id']) for p in best)
     log.insert(tk.END,
         f"\nBEST: [{best_str}]\n"
         f"COST: {cost}\n")

    

        
     canvas.delete("path")
     for i in range(len(best)-1):
            canvas.create_line(best[i]['x'], best[i]['y'],
                               best[i+1]['x'], best[i+1]['y'],
                               fill="blue", tags="path")
            
     
     costs = [h['current_cost'] for h in hist] 

     iterations = list(range(len(costs)))

     plt.figure()
     plt.plot(iterations, costs)
     plt.xlabel("Iteration")
     plt.ylabel("Cost")
     plt.title("Cost vs iteration")
     plt.grid()
     plt.show()   

    
    tk.Button(panel, text="Run SA", command=run).pack(pady=5)

    tk.Button(panel, text="Clear",
              command=lambda: (plants.clear(),
                               selected.clear(),
                               canvas.delete("all"),
                               log.delete(1.0, tk.END),
                               sel_lbl.config(text="Selected: none"))
              ).pack()
