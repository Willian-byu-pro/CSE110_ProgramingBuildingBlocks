# added a margin of difference in the analysis between the countries filtered by the selected year.







with open("life-expectancy.txt", encoding="utf-8") as file_variable:

 next(file_variable)  # Pula o cabeçalho
 

 arquiv = []    

 for line in file_variable:  # Lê linha por linha do arquivo

       Entity, Code, Year, Life_expectancy = line.strip().split(",")  # Remove espaços extras e divide 
        
       arquiv.append( (str(Entity), str(Code), int(Year), float(Life_expectancy)))
       



consult = int(input("Enter the year of interest: "))
print()






min_life_expectancy = 999999
min_entity = "" # It doesn't matter what you set this to, it just needs to be declared
min_year = 99999

for item in arquiv:
    m_entity = item[0] # Product name is the first part
    m_life_expectancy = item[3] 
    m_year = item [2]

    if  m_life_expectancy < min_life_expectancy:
        # This is the new max
        min_life_expectancy = m_life_expectancy
        # Also save this product name as the max product
        min_entity = m_entity
        min_year = m_year



max_life_expectancy = -1
max_entity = "" # It doesn't matter what you set this to, it just needs to be declared
max_year = -1

for item in arquiv:
    x_entity = item[0] # Product name is the first part
    x_life_expectancy = item[3] 
    x_year = item [2]

    if  x_life_expectancy > max_life_expectancy:
        # This is the new max
        max_life_expectancy = x_life_expectancy
        # Also save this product name as the max product
        max_entity = x_entity
        max_year = x_year








max_y_life_expectancy = -1
max_y_entity = "" # It doesn't matter what you set this to, it just needs to be declared
max_y_year = -1


for item in arquiv:
    y_year = item [2]

    if  y_year == consult:

     y_entity = item[0] # Product name is the first part
     y_life_expectancy = item[3] 
     

    

     if  y_life_expectancy > max_y_life_expectancy:
        # This is the new max
        max_y_life_expectancy = y_life_expectancy
        # Also save this product name as the max product
        max_y_entity = y_entity
        max_y_year = y_year




min_z_life_expectancy = 999999
min_z_entity = "" # It doesn't matter what you set this to, it just needs to be declared
min_z_year = 99999

for item in arquiv:
   z_year = item [2]

   
   if z_year == consult:


    z_entity = item[0] # Product name is the first part
    z_life_expectancy = item[3] 
    

    if  z_life_expectancy < min_z_life_expectancy:
        # This is the new max
        min_z_life_expectancy = z_life_expectancy
        # Also save this product name as the max product
        min_z_entity = z_entity
        min_z_year = z_year
   
   
all = []
repeat = 0


for item in arquiv:
   year_consult = item[2]

   if year_consult == consult:
      
      expctancy_consult = item[3]
      all.append(float(expctancy_consult))
      repeat += 1

total =( sum(all)/repeat)



      


   



print(f"The overall max life expectancy is: {max_life_expectancy} from {max_entity} in {max_year}")
print(f"The overall min life expectancy is: {min_life_expectancy} from {min_entity} in {min_year}")

print()

print(f"For the year {consult}")

print()

diferença = max_y_life_expectancy - min_z_life_expectancy
        
print(f"The average life expectancy across all countries was {total:.2f}")
print(f"The max life expectancy was in {max_y_entity} with {max_y_life_expectancy}")
print(f"The min life expectancy was in {min_z_entity} with {min_z_life_expectancy}")
print(f"The margin of difference between them is:{diferença}")


        
