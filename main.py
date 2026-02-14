# It needs an input parameter called scale with type double and a external object call diagram which is an element IntGrfnet

import powerfactory #importing of pf module
import pandas as pd

app = powerfactory.GetApplication() # Calling app Application object
script=app.GetCurrentScript()
Diagram=script.Diagram
scale = script.scale
elements = Diagram.GetChildren(1, '*.IntGrf')

for el in elements:
  Grfcon = el.GetChildren(1, '*.IntGrfcon')
  name = el.sSymNam;
    
  x_val = el.rCenterX
  y_val = el.rCenterY

  el.rCenterX = x_val*scale
  el.rCenterY = y_val*scale
  
  if 'd_lin' == name:
    app.PrintPlain(el.loc_name)
    for Grf in Grfcon:
      vec_x = Grf.rX
      vec_y = Grf.rY
      n = len(vec_x)
      for i in range(n):
        if vec_x[i] != -1 and vec_y[i] != -1:
          vec_x[i] = vec_x[i]*scale
          vec_y[i] = vec_y[i]*scale
        
      Grf.rX = vec_x
      Grf.rY = vec_y

app.Rebuild(2)

for el in elements:
  Grfcon = el.GetChildren(1, '*.IntGrfcon')
  name = el.sSymNam;
  x_val = el.rCenterX
  y_val = el.rCenterY
  
  if 'd_lin' == name:
    for Grf in Grfcon:
      vec_x = Grf.rX
      vec_y = Grf.rY

      n = len(vec_x)
      for i in range(n):
        if vec_x[i] != -1 and vec_y[i] != -1:
          error_x = abs((x_val - vec_x[i])/x_val)
          error_y = abs((y_val - vec_y[i])/y_val)
          if error_x > 0.1 or error_x > 0.1:
            vec_x[i] = -1.0
            vec_y[i] = -1.0
        
      Grf.rX = vec_x
      Grf.rY = vec_y
app.Rebuild(2)
