'''Type casting:->
    the process of converting an object from one
    datatype to another data type
types: 1. implicit tc :->Automatically done by python interpreter
                       ->seen when we perform oerations with diff dataypes
                                               expression,assignment etc;
                       ->lower datatype boolean int float counts----->bigger datatype                     
                       -> to avoid data loss
                       
       2.  explicit tc :-> manually or externally done by user.
                        -> Make use of built-in functions.
                        ->to avoid unexpected behaviour.


'''
'''
b=True
i=10
f=3.14
c=2+2j
#sum=b+i
sum=b+f+i
sum=b+c
print(type(sum))
print(sum)
'''

b=True
i=10
f=456.89
c=2+2j
sum=f+c
print(sum)


'''explicit Type casting'''

ib=bool(i)
print(ib)

fb=bool(f) #false because of 0
print(fb)

cb=bool(c)
print(cb) #true beacuse of non zero

fi=int(f)
print(fi) #because of int it is printed as without decimal
'''
ci=int(c) #TypeError: int() argument must be a string,
          #a bytes-like object or a real number, not 'complex'
print(ci)

co,plex cant be done

cf=float(c)
print(cf)
#complex cannt to done

multi value datatype there is no concept of implicit type casting
there is only possible explicit tc




MVD = list ->tuple: 
           ->set:
           ->dict:
           ->str:
 '''
