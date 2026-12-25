"""lokale assen: x langs de voorgevel (links -> rechts gezien vanaf de Grote Markt), y naar achter (koor), oorsprong = midden voorgevel op de as van de kerk"""
import numpy as np,math,os
P=os.path.dirname(os.path.abspath(__file__)); a,b,e,h=78440,389980,78600,390110; D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy')
HOEK=math.atan2(.802,-.597); c,s=math.cos(HOEK),math.sin(HOEK); O=(78542.75,390051.75)
def rd(x,y): return O[0]+x*c-y*s,O[1]+x*s+y*c
def lok(X,Y): X=np.asarray(X,float)-O[0]; Y=np.asarray(Y,float)-O[1]; return X*c+Y*s,-X*s+Y*c
def _v(A,x,y):
    X,Y=rd(np.asarray(x,float),np.asarray(y,float)); i=np.clip(((h-Y)*2).astype(int),0,A.shape[0]-1); j=np.clip(((X-a)*2).astype(int),0,A.shape[1]-1); return A[i,j]
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
