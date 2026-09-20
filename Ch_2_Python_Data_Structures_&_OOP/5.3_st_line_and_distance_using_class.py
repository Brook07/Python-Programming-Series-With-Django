class Point:

  def __init__(self,x,y): #constructor to initialize the x and y coordinates of the point
    self.x_cod = x
    self.y_cod = y

  def __str__(self): #magic method to format the output of the point in the form <x,y>
    return '<{},{}>'.format(self.x_cod,self.y_cod)

  def euclidean_distance(self,other):
    return ((self.x_cod - other.x_cod)**2 + (self.y_cod - other.y_cod)**2)**0.5

  def distance_from_origin(self):
    return self.euclidean_distance(Point(0,0))


class Line:

  def __init__(self,A,B,C):
    self.A = A
    self.B = B
    self.C = C

  def __str__(self):
    return '{}x + {}y + {} = 0'.format(self.A,self.B,self.C)

  def point_on_line(self, point):
    if self.A * point.x_cod + self.B * point.y_cod + self.C == 0:
      return "lies on the line"
    else:
      return "does not lie on the line"

  def shortest_distance(self, point):
    return abs(self.A * point.x_cod + self.B * point.y_cod + self.C) / (self.A ** 2 + self.B ** 2) ** 0.5



l1 = Line(1,1,-2)
p1 = Point(1,10)
p2 = Point(1,1)
print(l1)
print(p1)
print(p2)
print(p1.euclidean_distance(p2))
print(p1.distance_from_origin())
print(p2.distance_from_origin())
print(l1.point_on_line(p1))
print(l1.point_on_line(p2))

l1.shortest_distance(p1)