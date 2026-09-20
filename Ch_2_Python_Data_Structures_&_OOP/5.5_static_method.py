"""@Static Method: A static method is a method that belongs to the class rather than an instance of the class.
 It does not require an instance to be called and can be called directly on the class itself. 
 Static methods are defined using the @staticmethod decorator.
In this example, we have a Lion class with a private class variable __water_source that represents the water source for all lions. 
The drinks_water method is an instance method that prints the name of the lion and the water source. 
The get_water_source method is a static method that returns the value of the private class variable __water_source.
 We create an instance of the Lion class named simba and call the drinks_water method on it.
   We also call the get_water_source static method directly on the Lion class to retrieve the water source for lions.  """

class Lion:
  __water_source="well in the circus"

  def __init__(self,name, gender):
      self.__name=name
      self.__gender=gender

  def drinks_water(self):
      print(self.__name,
      "drinks water from the",Lion.__water_source)

  @staticmethod
  def get_water_source():
      return Lion.__water_source

simba=Lion("Simba","Male")
simba.drinks_water()
print( "Water source of lions:",Lion.get_water_source())