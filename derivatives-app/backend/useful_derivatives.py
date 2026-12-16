from manim import *
import sympy as sp
import general_derivatives as gd
import requests 
import time
#Global variables
final_coefficients=[]
final_powers=[]
null_points=[]
extreme_points=[]
turning_points=[]
function_text=""
zeros_x_coords=[[],[],[]]


    
class Derivatives(Scene):
    def construct(self):
        self.update_progress_value(0)
        self.update_time_value(1,"s")
       
        global function_text
        coefficients,powers,function_text,min,max=gd.get_input()

        #create axes

       
        final_coefficients,final_powers,null_points,extreme_points,turning_points,zeros_x_coords=gd.create_functions(coefficients,powers)

        x_val,y_val,x_step,y_step,ax,x_val2,y_val2=gd.size_axes(min,max)
        # define a bunch of starting variables
        self.add(ax)
       
        tex=MathTypst("f(x)=").to_corner(UL).scale(0.5)
      
        self.add(tex)
        
        curves,colors,texts,zeros,hiding_rects,longest_widths,tects,final_ranges,ze=gd.starting_variables()
        self.add(ze)
        texts.append(tex)
        for i in range(0,3): # Draw Functions and Zeros (goes through all three functions)
            if i !=0:
                self.update_time_value((i*2)+1,"s")

            coefficients,powers,op,ranges,cur=gd.find_ranges(i,x_val,y_val,x_val2,y_val2)
         
            cur,final_ranges,curves,tec,tects,hiding_rects=gd.draw_graph(i,ranges,cur,ax,final_ranges,coefficients,powers,colors,curves,texts,op,tects,longest_widths,hiding_rects)
          
            hiding_rects,zero_v_group,points=gd.zeroes(i,colors,longest_widths,hiding_rects,ax,zeros)
            self.remove(
                hiding_rects[0],
                hiding_rects[1]
            )
            self.add(
                hiding_rects[0],
                
            )
            if len(points) !=0:
                self.add(
                    
                    hiding_rects[1]
                )
            #animate all of the above
            
            self.play(
                Create(VGroup(*cur)),
                Transform(
                        texts[i],
                        tec
                    ),
                run_time=3
            )
            self.update_progress_value((i*2)+1)
            self.update_time_value((i*2)+1,"e")
          
            self.update_time_value((i*2)+2,"s")
            self.play(
                Create(points),
                Write(zero_v_group),
                run_time=2
            )
            self.update_progress_value((i*2)+2)
            self.update_time_value((i*2)+2,"e")
            
            
        if len(null_points)<4:
            for i in range(0,2):
                null_points.append(Dot(1000,0))

        #Extreme Points

       
        hiding_rects,extremes,extreme_labels,title,tu=gd.show_extremes(hiding_rects,colors,ax)
        self.wait(2)
        self.update_time_value(7,"s")
        self.play(
            FadeOut(VGroup(*curves[2])),
            FadeOut(texts[2]),
            FadeOut(null_points[2]),
            FadeOut(null_points[0]),
            Write(title),
            run_time=3
        )
        self.update_progress_value(7)
        self.update_time_value(7,"e")
    
        null_points_v_group=VGroup(*null_points[1])
        
        self.update_time_value(8,"s")
        self.play(
            Write(VGroup(*extreme_labels)),
            *[
                ReplacementTransform(null_points_v_group[j],VGroup(*extremes)[j])
                for j in range(0,len(extremes))
            ],
            
            Create(hiding_rects[2]),
            run_time=3
        )
        self.update_progress_value(8)
        self.update_time_value(8,"e")
        self.wait(2)
        
        self.update_time_value(9,"s")
        hiding_rects,turns,turning_labels=gd.show_turns(hiding_rects,colors,ax)
        self.play(
            
            FadeIn(VGroup(*curves[2])),
            FadeIn(texts[2]),
            FadeIn(null_points[2]),
            FadeOut(extremes),
            Write(tu),
            run_time=3
        )
        self.update_progress_value(9)
        self.update_time_value(9,"e")
        #Turning Points
      
        
        show_curves=[]
        extremes_first_derivative=[]
        #create graphs to show curvature
        show_curves=gd.show_curvature(ax,x_val,x_val2)
       
        if turning_points != []:
            self.update_time_value(10,"s")
            self.play(
                ReplacementTransform(VGroup(*null_points[2]),VGroup(*extremes_first_derivative)),
                run_time=2
            )
            self.update_progress_value(10)
            self.update_time_value(10,"e")
            self.update_time_value(11,"s")
            self.play(
                Create(VGroup(*show_curves)),
                Write(VGroup(*turning_labels)),
                ReplacementTransform(VGroup(*extremes_first_derivative),VGroup(*turns)),
                Create(hiding_rects[3]),
                run_time=3
            )
            self.update_progress_value(11)
            self.update_time_value(11,"e")
            self.wait(3)
        else:
            second_derivative_value=gd.final_function(0,final_coefficients[2],final_powers[2])
            if second_derivative_value !=0:
                self.update_time_value(12,"s")
                self.play(
                    Create(VGroup(*show_curves)),
                    
                    run_time=3
                )
                self.update_progress_value(12)
                self.update_time_value(12,"e")
            self.wait(3)
        
    
    def update_progress_value(self,number:int):
        output=str(number)+"/12"
        print(function_text+"aaaaa")
        r=requests.post("http://localhost:8000/change-rendering-infos/",json={"function":function_text,"info":output},timeout=2)

    def update_time_value(self,number:int,beginning):
        output=str(number)
        print(function_text+"bbbbb")
        ti=time.time()
        r=requests.post("http://localhost:8000/change-time-infos/",json={"render":output,"time":ti,"start":beginning},timeout=2)