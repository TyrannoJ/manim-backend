import sympy as sp
import numpy as np
from manim import *
import math
final_coefficients=[]
final_powers=[]
null_points=[]
extreme_points=[]
turning_points=[]
fractions=False
zeros_x_coords=[[],[],[]]

def check_input(func):
    coefficients=[]
    powers=[]
    
    
    accepted=True
    
    
    #fu=func.split("+")
    fu=[""]
    #seperate equations
    element=0 
    for i,f in enumerate(func):
        if f != "+" and f != "-":

            fu[element]+=f
        else:
            if f=="+":
                element+=1
                fu.append("")
            elif f=="-":
                
                if i !=0:
                    element+=1
                    fu.append("")
                fu[element]+="-"
                
    
    print("check")
    for f in fu:
        for a in f:
            if not ( 47<ord(a)<58 or a=="-" or a=="." or a=="x" or a=="/"):
                accepted=False
    print("check2")
    for f in fu: #make equations to numbers
        has_x=False
        coefficient=""
        power=""
        for a in f:
            
            if 47<ord(a)<58 or a=="-" or a=="." or a=="/":
                if has_x != True:
                    coefficient=coefficient+a
                else:
                    power=power+a
            else:
                has_x=True
        
        try:
            if coefficient=="":
                coefficient="1"
            if coefficient=="-":
                coefficient="-1"
            if has_x==False:
                power=0
            if power=="":
                power=1
            fraction=False
            print(coefficient)
            print(fraction)
            for c in coefficient:
                if c=="/":
                    fraction=True
            
            if fraction:
                frac=coefficient.split("/")
                
                print(float(frac[0])/float(frac[1]))
                coefficient=float(float(frac[0])/float(frac[1]))
            coefficients.append(float(coefficient))
            powers.append(int(power))
        except:
            accepted=False
            print("Invalid Input")
    print(coefficients)
    print(powers)

    return accepted

def get_input():
    coefficients=[]
    powers=[]
    accepted=False
    while accepted==False:
        accepted=True
        func=str(input())
        min=int(input())
        max=int(input())
        
        function_text=func
        #fu=func.split("+")
        fu=[""]
        #seperate equations
        element=0 
        for i,f in enumerate(func):
            if f != "+" and f != "-":

                fu[element]+=f
            else:
                if f=="+":
                    element+=1
                    fu.append("")
                elif f=="-":
                    
                    if i !=0:
                        element+=1
                        fu.append("")
                    fu[element]+="-"
                    
        
        for f in fu: #make equations to numbers
            has_x=False
            coefficient=""
            power=""
            for a in f:
                
                if 47<ord(a)<58 or a=="-" or a=="." or a=="/":
                    if has_x != True:
                        coefficient=coefficient+a
                    else:
                        power=power+a
                else:
                    has_x=True
            
            try:
                if coefficient=="":
                    coefficient="1"
                if coefficient=="-":
                    coefficient="-1"
                if has_x==False:
                    power=0
                if power=="":
                    power=1
                fraction=False
                
                for c in coefficient:
                    if c=="/":
                        fraction=True
                
                if fraction:
                    frac=coefficient.split("/")
                    global fractions
                    fractions=True
                    
                    coefficients.append([float(frac[0]),float(frac[1])].copy())
                else:
                    coefficients.append(float(coefficient))
                powers.append(int(power))
            except:
                accepted=False
                print("Invalid Input")
    if coefficients==[]:
        coefficients=[1]
    if powers==[]:
        powers=[1]
    return coefficients,powers,function_text,min,max

def create_functions(coefficients,powers):
    #calculate all important values
    
    for i in range(0,4):
        
        coeff=[]
        for f in coefficients:
            if type(f)==list:
                coeff.append(f.copy())
            else:
                coeff.append(f)
        final_coefficients.append(coeff.copy())
        final_powers.append(powers.copy())
        solutions=zero_points(coefficients,powers,i)
        # print(final_coefficients)
        # print(final_powers)
        if i !=3:
            if solutions:
                try:
                    for s in solutions:
                        
                        
                        
                        zeros_x_coords[i].append(s)
                        
                except:
                    print("weird zeros, don't worry")
                zeros_x_coords[i].sort()
            for j in range(0,len(powers)):
                coefficients[j],powers[j]=make_derivative(coefficients[j],powers[j])
                print(coefficients)
                print(i)
    
    return final_coefficients,final_powers,null_points,extreme_points,turning_points,zeros_x_coords
    
    
def make_derivative(co,pow):
    if type(co)==float:
        co=round(co*pow,3)
        if abs(co)==0.0:
            co=0.0
    else:
        co[0]=round(co[0]*pow,3)
        finished=False
        while not finished:
            finished=True
            for i in range(2,int(co[1])+1):
                if co[0]%i==0 and co[1]%i==0 and i<=co[0]:
                    co[0]/=i
                    co[1]/=i
                    finished=False
        if co[1]==1:
            co=co[0]
            
    if pow >0:
        pow-=1
    return co,pow
def final_function(x,co,po):
    #calculate function value at point x
    y=0
    for i in range(0,len(po)):
        if po[i]>=0:
            if type(co[i])==float:
                y=y+co[i]*pow(x,po[i])
            else:
                y=y+(co[i][0]/co[i][1])*pow(x,po[i])
    return y
def zero_points(co,po,iteration):
    x = sp.Symbol('x')
    a=0
    for i in range(0,len(po)):
        if po[i]>=0:
            if type(co[i])==float:
                a=a+co[i]*x**po[i]
            else:
                a=a+(co[i][0]/co[i][1])*x**po[i]
    
    
    points=sp.solveset(a,x,domain=sp.S.Reals)
    
    if type(co[0])==list:
        if co[0][0]==0 and po[0]<=0:
            points=sp.solveset(1,x,domain=sp.S.Reals)
    else:
        if co[0]==0 and po[0]<=0:
            points=sp.solveset(1,x,domain=sp.S.Reals)
    
    if iteration==1 and points:
        
        for p in points:
            extreme_points.append([p.evalf(3),final_function(p.evalf(3),final_coefficients[0],final_powers[0]).evalf(3)])
        extreme_points.sort(key=lambda item: item[0])
    if iteration==2:
        for p in extreme_points: #add type to extreme points
            value=""
            second_derivative_value=final_function(p[0],final_coefficients[2],final_powers[2])
            
            if second_derivative_value==0:
                value="TEP"
            if second_derivative_value>0:
                value="TIP"
            if second_derivative_value<0:
                value="HOP"
            p.append(value)
        if points:
            
            for p in points:
                
                turning_points.append([p.evalf(3),final_function(p.evalf(3),final_coefficients[0],final_powers[0]).evalf(3)])
        
            turning_points.sort(key=lambda item: item[0])
            

    if iteration==3:
        for p in turning_points: #add type to turning points
            value=""
            third_derivative_value=final_function(p[0],final_coefficients[3],final_powers[3])
            
            if third_derivative_value==0:
                left_value=final_function(p[0].evalf(3)-0.01,final_coefficients[2],final_powers[2])
                right_value=final_function(p[0].evalf(3)+0.01,final_coefficients[2],final_powers[2])
                
                value=""
                if left_value>0:
                    value=value+"L-"
                else:
                    value=value+"R-"

                if right_value>0:
                    value=value+"L"
                else:
                    value=value+"R"
            if third_derivative_value>0:
                value="R-L"
            if third_derivative_value<0:
                value="L-R"
            p.append(value)
        

    return(points)


def size_axes(min_val,max_val):

    if max_val==-1 and min_val==-1:
        highest_x_value=0
        lowest_x_value=0
        for ze in zeros_x_coords:
            for z in ze:
                if z>highest_x_value:
                    highest_x_value=z
                if z<lowest_x_value:
                    lowest_x_value=z
        highest_y_value=0
        lowest_y_value=0
        for ex in extreme_points:
            if ex[1]>highest_y_value:
                highest_y_value=ex[1]
            if ex[1]<lowest_y_value:
                lowest_y_value=ex[1]
        for tu in turning_points:
            if tu[1]>highest_y_value:
                highest_y_value=tu[1]
            if tu[1]<lowest_y_value:
                lowest_y_value=tu[1]
        
        for i,(co,po) in enumerate(zip(final_coefficients,final_powers)):
            if i !=3:
                y=final_function(0,co,po)
                if y<lowest_y_value:
                    lowest_y_value=y
                if y>highest_y_value:
                    highest_y_value=y

        #create axes
        
        x_val=1.5*max(highest_x_value,abs(lowest_x_value))
        y_val=2*max(highest_y_value,abs(lowest_y_value))
        
        
        if 0>x_val>-1:
            x_val=-1
        elif 1>x_val>0:
            x_val=1
        if 0>y_val>-1:
            y_val=-1
        elif 1>y_val>0:
            y_val=1
        
        x_val=round(x_val,2)
        y_val=round(y_val,2)
        
        if x_val==0:
            if y_val==0:
                cutoff=10
            else:
                cutoff=y_val*2
            for x in np.arange(float(-100),float(100),0.1):
                y=final_function(x,final_coefficients[0],final_powers[0])
                if abs(y)<cutoff:
                    x_val=abs(x)*1.5
                    break
            if x_val==0:
                x_val=5
        if y_val==0:
            y_val=10
        x_val2=-x_val
        if y_val>0:
            y_val2=-y_val
        else:
            y_val2=y_val
            y_val=abs(y_val)
        x_step=round(x_val/4,2)
        if x_step>0.1:
            x_step=round(x_step,1)
        if x_step >0.5:
            x_step=round(x_step)
        if x_step==0:
            x_step=1
        y_step=round(y_val/4,2)
        if y_step>0.1:
            y_step=round(y_step,1)
        if y_step >0.5:
            y_step=round(y_step)
        if y_step==0:
            y_step=1
        x_size=13
        y_size=7
    else:
        x_val=max_val
        x_val2=min_val
        highest_y_value=-math.inf
        lowest_y_value=math.inf
        for x in np.arange(float(x_val2),float(x_val),0.1):
            y=final_function(x,final_coefficients[0],final_powers[0])
            if y>highest_y_value:
                highest_y_value=y
            if y<lowest_y_value:
                lowest_y_value=y
        y_val=round(highest_y_value,2)
        y_val2=round(lowest_y_value,2)
        if y_val2==y_val:
            y_val+=1
        x_step=round((abs(x_val)+abs(x_val2))/8,2)
        if x_step>0.1:
            x_step=round(x_step,1)
        if x_step >0.5:
            x_step=round(x_step)
        if x_step==0:
            x_step=1
        y_step=round((abs(y_val)+abs(y_val2))/8,2)
        if y_step>0.1:
            y_step=round(y_step,1)
        if y_step >0.5:
            y_step=round(y_step)
        if y_step==0:
            y_step=1
        print(y_val)
        print(y_val2)
        x_size=12
        y_size=6
    ax=Axes(
        (x_val2,x_val,x_step),
        (y_val2,y_val,y_step),
        x_size,
        y_size,
        
        x_axis_config={
            "include_numbers": True,
            "include_tip": False,
            "label_constructor": MathTypst,
            
            
        },
        y_axis_config={
            "include_numbers": True,
            "include_tip": False,
            "label_constructor": MathTypst,
            
        },
            ).set_z_index(-3)
    return x_val,y_val,x_step,y_step,ax,x_val2,y_val2

def starting_variables():
    
    curves=[]
    colors=color_gradient([BLUE,GREEN,RED],3)
    texts=[]
    zeros=VGroup()
    ze=Typst("Zeros").scale(0.7).to_corner(DL).shift(2.5*UP)
    zeros.add(ze)
    
    hiding_rects=VGroup(
        Rectangle(stroke_width=0,fill_color=BLACK,fill_opacity=0.5) for i in range(0,4)
    )
    hiding_rects[0].to_corner(UL)
    hiding_rects[1].to_corner(DL)
    hiding_rects[2].to_corner(UR)
    hiding_rects[3].to_corner(DR)
    longest_widths=[1,1,1,1]
    tects=VGroup()
    final_ranges=[]
    return curves,colors,texts,zeros,hiding_rects,longest_widths,tects,final_ranges,ze

def find_ranges(i,x_val,y_val,x_val2,y_val2):
    coefficients=final_coefficients[i]
    powers=final_powers[i]
    if i==0:
        op=1
    else:
        op=0.5
    
    ranges=[]
    in_frame=False
    current_lower_boundary=round(x_val2)
    current_upper_boundary=round(x_val)
    cur=[]
    #find ranges where the functions is in the visible range
    for x in np.arange(float(x_val2),float(x_val),0.1):
                    
        if abs(final_function(x,coefficients,powers))<abs(y_val):
            if not in_frame:
                current_lower_boundary=x-0.1
            in_frame=True
        else:
            if in_frame:
                current_upper_boundary=x+0.1
                ranges.append([current_lower_boundary,current_upper_boundary])
            in_frame=False
    if ranges==[]:
        ranges.append([current_lower_boundary,current_upper_boundary])
    return coefficients,powers,op,ranges,cur


def draw_graph(i,ranges,cur,ax,final_ranges,coefficients,powers,colors,curves,texts,op,tects,longest_widths,hiding_rects):
    for r in ranges:
        cur.append(ax.plot(lambda x:final_function(x,coefficients,powers),color=colors[i],x_range=(r[0],r[1])).set_stroke(opacity=op).set_z_index(-2))
    final_ranges.append(ranges)
    tec:MathTypst
    curves.append(cur)
    #write function
    if i==0:
        text=rf"f(x)="
    elif i==1:
        text=rf"f'(x)="
    elif i==2:
        text=rf"f''(x)="
    function_sorter=[]
    for co,po in zip(coefficients,powers):
        function_sorter.append([co,po])
    function_sorter.sort(key=lambda x:x[1],reverse=True)
    
    for j,co in enumerate(function_sorter):
        if j==0 or str(co[0])[0]=="-" or co[1]<0:
            pass
        elif co[0]==0:
            continue
        else:
            text+="+"
        
        if type(co[0])!=float and type(co[0])!=int:
            if co[0][0].is_integer():
                co[0][0]=int(co[0][0])
            if co[0][1].is_integer():
                co[0][1]=int(co[0][1])
            
                
            if co[0][0]==0.0:
                if j==0:
                    text+="0"
                    continue
                else:
                    continue

            if co[1]==0:
                text=text+rf"{co[0][0]}/{co[0][1]}"
            elif co[1]==1:
                text=text+rf"{co[0][0]}/{co[0][1]}*x"
            elif co[1]<0:
                text=text
            else:
                text=text+rf"{co[0][0]}/{co[0][1]}*x^{co[1]}"
        else:
            if co[0].is_integer():
                co[0]=int(co[0])
            
            if co[1]==0:
                text=text+rf"{co[0]}"
            elif co[1]==1:
                text=text+rf"{co[0]}*x"
            elif co[1]<0:
                text=text
            else:
                text=text+rf"{co[0]}*x^{co[1]}"
    shift_val=0.5
    global fractions
    if fractions:
        shift_val=0.7
    if i==0:
        tec=MathTypst(text,color=colors[i]).scale(0.5).to_corner(UL)
        texts.append(tec.copy())
    elif i==1:
        tec=MathTypst(text,color=colors[i]).scale(0.5).to_corner(UL).shift(shift_val*DOWN)
        texts.append(tec.copy())
    elif i==2:
        tec=MathTypst(text,color=colors[i]).scale(0.5).to_corner(UL).shift(shift_val*2*DOWN)
        
        texts.append(tec.copy())

    tects.add(tec)
    longest_widths[0]=max(longest_widths[0],tec.get_width())
    hiding_rects[0].stretch_to_fit_height(i*0.5+0.5)
    hiding_rects[0].stretch_to_fit_width(max(longest_widths[0],tec.get_width()))
    hiding_rects[0].move_to(tects.get_center())
    hiding_rects[0].align_to(tec,DOWN).set_z_index(-1)
    return cur,final_ranges,curves,tec,tects,hiding_rects

def zeroes(i,colors,longest_widths,hiding_rects,ax,zeros):
    solutions=zeros_x_coords[i]
    
    
    current_zeros=[]
    
    # create zero points and zero texts
    points=VGroup()
    if solutions:
        
        for s in solutions:
            so=s.evalf(3)
            ze=Typst(str(so),color=colors[i]).scale(0.5).to_corner(DL).shift(RIGHT*(len(current_zeros)))
            zeros.add(ze)
            current_zeros.append(ze)
        
        points=VGroup(
            *[Dot(ax.c2p(sol, 0), color=colors[i]) for sol in solutions]
        )
        
        
        
        
    zero_v_group=VGroup(*current_zeros).shift(UP*(2.5-(0.5*i+0.5)))
    longest_widths[1]=max(longest_widths[1],zero_v_group.get_width())
    hiding_rects[1].stretch_to_fit_height(i*0.5+1)
    hiding_rects[1].stretch_to_fit_width(max(zero_v_group.get_width(),longest_widths[1]))
    hiding_rects[1].move_to(zeros.get_center())
    hiding_rects[1].align_to(zero_v_group,DOWN).set_z_index(-1)
    
    if not points:
        points=VGroup()
    null_points.append(points)
    return hiding_rects,zero_v_group,points


def show_extremes(hiding_rects,colors,ax):
    title=Typst("Extreme Points").scale(0.7).to_corner(UR)
    
            
    
    
    extremes=VGroup(
        *[Dot(ax.c2p(ex[0], ex[1]), color=colors[1]) for ex in extreme_points]
    )
    extreme_labels=VGroup(
        *[Text(rf"{ex[2]} ({ex[0]} ,{ex[1]})",color=colors[1]).scale(0.35).to_corner(UR).shift(DOWN*(i/2+0.5)) for i,ex in enumerate(extreme_points)]
    )
    hiding_rects[2].stretch_to_fit_height(len(extreme_labels)*0.5+0.5)
    hiding_rects[2].stretch_to_fit_width(extreme_labels.get_width())
    hiding_rects[2].move_to(extreme_labels.get_center())
    hiding_rects[2].align_to(extreme_labels,DOWN).set_z_index(-1)
    
    
    
    tu=Typst("Turning Points").scale(0.7).to_corner(DR).shift(2.5*UP)
    return hiding_rects,extremes,extreme_labels,title,tu

def show_turns(hiding_rects,colors,ax):
    turns=VGroup(
        *[Dot(ax.c2p(tu[0], tu[1]), color=colors[2]) for tu in turning_points]
    )
    turning_labels=VGroup(
        *[Text(rf"{tu[2]} ({tu[0]} ,{tu[1]})",color=colors[2],t2c={"R":YELLOW,"L":PURPLE}).scale(0.35).to_corner(DR).shift(UP*(2-(i/2))) for i,tu in enumerate(turning_points)]
    )
    hiding_rects[3].stretch_to_fit_height(len(turning_labels)*0.5+0.5)
    hiding_rects[3].stretch_to_fit_width(turning_labels.get_width())
    hiding_rects[3].move_to(turning_labels.get_center())
    hiding_rects[3].align_to(turning_labels,DOWN).set_z_index(-1)
    return hiding_rects,turns,turning_labels

def show_curvature(ax,x_val,x_val2):
    show_curves=[]
    for i in range(0,len(turning_points)):
        
        if turning_points[i][2][0]=="R":
            col=YELLOW
        else:
            col=PURPLE
        if i==0:
            cur=ax.plot(lambda x:final_function(x,final_coefficients[0],final_powers[0]),color=col,x_range=(x_val2,turning_points[i][0])).set_z_index(-2)
        else:
            cur=ax.plot(lambda x:final_function(x,final_coefficients[0],final_powers[0]),color=col,x_range=(turning_points[i-1][0],turning_points[i][0])).set_z_index(-2)
        show_curves.append(cur)
    
    if turning_points !=[]:
        if turning_points[len(turning_points)-1][2][2]=="R":
            col=YELLOW
        else:
            col=PURPLE
        cur=ax.plot(lambda x:final_function(x,final_coefficients[0],final_powers[0]),color=col,x_range=(turning_points[len(turning_points)-1][0],x_val)).set_z_index(-2)
        show_curves.append(cur)
    else:
        
        second_derivative_value=final_function(0,final_coefficients[2],final_powers[2])
        if second_derivative_value !=0:

            if second_derivative_value<0:
                col=YELLOW
            else:
                col=PURPLE
                
            cur=ax.plot(lambda x:final_function(x,final_coefficients[0],final_powers[0]),color=col,x_range=(x_val2,x_val))#.set_z_index(-2)
            show_curves.append(cur)
        else:
            pass
    return show_curves
    
    