cutoffs=[("Pilani","CS",327),
         ("Pilani","Chemical",247),
         ("Pilani","Eco",271),
         ("Pilani","Bio",236),
         ("Goa","CS",301),
         ("Goa","Chemical",239),
         ("Goa","Eco",263),
         ("Goa","Bio",234),
         ("Hyderabad","CS",298),
         ("Hyderabad","Chemical",238),
         ("Hyderabad","Eco",261),
         ("Hyderabad","Bio",234)
         ]
Pilani= {}
Goa = {}
Hyderabad={}

for i in range(len(cutoffs)):
  value = cutoffs[i]
  if value[0]=="Pilani":
    Pilani.update( {value[1]:value[2]})
  if value[0]=="Goa":
    Goa.update( {value[1]:value[2]})
  if value[0]=="Hyderabad":
    Hyderabad.update( {value[1]:value[2]})

final = {"Pilani":Pilani,"Goa":Goa,"Hyderabad":Hyderabad}
print(final)

