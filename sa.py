import math 
import random 

def distance(plant1,plant2):
    
    x1 = plant1['x']
    y1 = plant1['y'] 

    x2 = plant2['x']
    y2 = plant2['y'] 


    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 )
    return distance 



def calcCost(chosen,allPlant) : #chosen is the sequnce of plsnt that the user chose
      plant_missed = 0 
      totalDistance = 0
      extra_watering = 0 

    #    claculate plant missed 

      for plant in allPlant : 
           if plant['needs_water'] ==1 : 
                if plant not in chosen :
                    plant_missed += 1

 #  claculate extra watering 
      for plant in chosen:
         if plant['needs_water']==0:  #don't need water   
          extra_watering += 1 

#   claculate the total distance 
      for i in range(len(chosen)-1):
         plantCurr = chosen[i]
         plantNext = chosen[i+1]
         totalDistance += distance(plantCurr,plantNext)

      cost = (totalDistance ) + extra_watering +  (plant_missed)


      return cost 
 
def choosing(current,allPlant):

    newSuccessor = current.copy()
    if not newSuccessor:
        return newSuccessor

    method = random.choice(["replace", "swaping","rotate"]) if len(newSuccessor) >= 2 else "replace"

    if method == "swaping":
        i,j = random.sample(range(len(newSuccessor)),2)
        newSuccessor[i],newSuccessor[j] = newSuccessor[j],newSuccessor[i]

    elif method == "replace":
        
        other = [p for p in allPlant if p not in newSuccessor]

        if other:
            i = random.randint(0, len(newSuccessor)-1)

            newSuccessor[i] = random.choice(other)


        



    elif method == "rotate":

        i,j = sorted(random.sample(range(len(newSuccessor)),2))
        newSuccessor[i:j+1] = reversed(newSuccessor[i:j+1])

    return newSuccessor    



# def swaping(chosen):
   
#    copyChosen = list(chosen)

# #    chang two plants randomly

#    i = random.randint(0 , len(chosen)-1)
#    j = random.randint(0, len(chosen)-1) 


#    while i == j:
#       j = random.randint(0, len(chosen)-1) 


#    copyChosen[i],copyChosen[j] = copyChosen[j],copyChosen[i] 

#    return copyChosen 



def SA(chosen , allPlant , maxTemp , coolingRate):


    # min Temp is 2 

    if not chosen or len(chosen) > len(allPlant):
        raise ValueError("Select at least one available plant.")
    if not math.isfinite(maxTemp) or maxTemp <= 2 or not 0 < coolingRate < 1:
        raise ValueError("Initial temperature must exceed 2 and cooling must be between 0 and 1.")
    Xcurr = chosen.copy()
    Xbest = Xcurr.copy()

    currCost = calcCost(Xcurr , allPlant)
    bestCost = calcCost(Xcurr , allPlant)

    currTemp = maxTemp 


    history = []

    while currTemp > 2 :

        Xnext = choosing(Xcurr,allPlant)    #ْXnext is swap list 
        nextCost = calcCost(Xnext , allPlant)


        
        oldCost = currCost

        E = currCost - nextCost


        if(E > 0):
            #if E is pos means next is better
            Xcurr = Xnext.copy()
            currCost = nextCost 
            note = "better"

            if(currCost < bestCost):
                Xbest = Xcurr.copy()
                bestCost = currCost

         

        else:
              
          if(math.exp(E/currTemp) > random.random()):
              Xcurr = Xnext 
              currCost = nextCost 
              note = "worse, but keep it"

          else : 
               note = "worse,reject it"
        
        
          


        history.append({
            'current_cost': round(oldCost,2),
            'next_cost' : round(nextCost,2),
            'order' : [p['id'] for p in Xcurr],
            'note'  : note 
        })

        currTemp = currTemp * coolingRate

    return Xbest , bestCost , history
