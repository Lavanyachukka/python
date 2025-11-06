'''#DICTIONARY DATA STRUCTURE (DICT data structure)
d={} # or d=dict() 
d[100]="srinu" #d[key]="values"
d[200]="ravi"
d[300]="shiva"
print(d)

#How to access data from the dictionary?
d={100:'srinu',200:'ravi',300:'shiva'}
print(d[100])
print(d[300])
print (d[400])

#How to update dictionaries?
#d[key]=value
d={100:'ram',200:'raju',300:'rani'}
print(d)
d[200]="pavan"
print(d)
d[400]="sam"
print(d) 

#How to delete elements from dictionary?
#del d[key]
d={100:"ram",200:"raj",300:"rani"}
print(d)
del d[100]
print(d)

#d.clear()
d={100:"ram",200:"raj",300:"rani"}
print(d)
d.clear()
print(d)

#del d :- ERROR
d={100:"ram",200:"raj",300:"rani"}
print(d)
del d
print(d)'''

#IMPORTANT FUNCTIONS OF DICTIONARY
#dict() :- to create dictionary
#len():-return the number of elements in the dictionary
#clear():-
#get():-to get the value associated with the key  
d={100:"srinu",200:"ram",300:"shiva"}
print(d[300])
print(d.get(100))
print(d.get(400,"Guest"))









