name = "utsav"
print(name[0])       # Access first character
print(name[-1])   # Access last character

print(len(name))

#basic string function

print(name.endswith("sav"))
print(name.startswith("ut"))
print(name.capitalize())

s = "Messi is the best football player in the world"
replaced_string =  s.replace("Messi","Ronaldo")
print(replaced_string)

s = " Goat "

print(s.upper())
print(s.lower())
print(s.strip())


#searching and checking funtion 

a = "I live in Nepal"
print(a.find("live")) # returns first index of "live" if not found returns -1

print(a.count('i'))