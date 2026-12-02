from collections import Counter

# ---------- Teil 1 ---------- #
input = "rgoogrovyrvrrgyorvrrgroryorvyvrrovyroggoogogoygrovyyogyoovogrvrorogyrogggygooyvvvgygvvygoogoorvoroyovorryorrryryvyygrvrvgrrgoyrgooyovvgggvyrrgoyrrgyvvryrgvyovryogrryrrovyrvoyroovrvgorygyyrgggooggyrryyyygovvoyoyrroryvoorygvgvrryyggrrrvggoovrovyyvgrrygvvygoyyygooyyrroyoyoogggyggyvryvyoggyryvrgoygrogyovvrryyrogrgyvyvoggyryyggyyyryvrgoyvyoygryygorgogygooyrrvggryyyvrrryogvyrgvyggyvyorggoygorrovyyryyyyrogryygvyyvggyvygyogyryoyvggrryorovyyvroyygvgvgryrygggyyyyvggogvgovrovoggvrgyogyvorvroroorrrrrrvryyyyoyvgrgoooggggogryyygrororyvygoorvvyoygyygoyvyygryryvvoooyorrgyovroyorygrrrgrooyooryvyyoogovyyvgrgyyryoroyrgryggvrvyygvggroggyyyrgyovooogyoogvgrroroogyvyryrrgrvoggoryygvvrooorvgyryyvrrrorvgvrygyoogvygyoooryoooyrogoyyovgvrryrgrgyggoygryyoyrggrvgrvyyyggvvrgrvvorvyoyrrooyooooyyoygryrrrgogoggorroovyggyvyygggyggoygovyyyogryyoyvrgyygyoooryyorygrvyvgyyoygyyyyyyovygoyrvygyyvvvvrgyorgyrvrgyryyyoovogggovvyvorrgrogrgorgvgyvygvgggogyrgrrvvyyrvgorgyvorgyryggvgoyvooygrvyrrvrrrvyvyovvyyvoyygyrryrororgrgorvyryoyryryrgyyrgyyyyryovygrrogyovrygyovggygrrvryrovyygrgvyrvgyrorrggvrgovyyoyvogryvg"
waypoints ="roygbv"
distance = 0
travel = 0
indexbefore = 1

length = len(waypoints)
waypoints = list(waypoints)

for buchstabe in input:
    index = waypoints.index(buchstabe) + 1
    distance += travel

    if indexbefore > index:
        travel = index + (length - indexbefore)
    elif indexbefore == index:
        travel = length
    else:
        travel = index - indexbefore
    indexbefore = index
    print(travel)
distance += travel
print("Lösung Teil 1: " + str(distance))
#3963 Lösung für etwas anderes

# ---------- Teil 2 ---------- #

inputlist = list(input)
rate = Counter(inputlist)
print(rate)

first = [list(rate)[-1],list(rate.values())[-1],list(rate)[0],list(rate.values())[0],list(rate)[1],list(rate.values())[1],list(rate)[2],list(rate.values())[2],list(rate)[3],list(rate.values())[3],]
# geordnete Liste erstellen
print(first)
inputpart2 = "r" * rate["r"] + "v" * rate["v"] + "b" * rate["b"] + "g" * rate["g"] + "y" * rate["y"] + "o" * rate["o"]
print(inputpart2)

waypoints ="roygbv"

distance = 0
travel = 0
indexbefore = 1

length = len(waypoints)
waypoints = list(waypoints)

for buchstabe in inputpart2:
    index = waypoints.index(buchstabe) + 1
    distance += travel

    if indexbefore > index:
        travel = index + (length - indexbefore)
    elif indexbefore == index:
        travel = length
    else:
        travel = index - indexbefore
    indexbefore = index
    print(travel)
distance += travel
print("Lösung Teil 2: " + str(distance))