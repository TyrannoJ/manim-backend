from manim import *
import sympy as sp
import numpy as np
import general_derivatives as gd

final_coefficients=[]
final_powers=[]
null_points=[]
extreme_points=[]
turning_points=[]

zeros_x_coords=[[],[],[]]
class Derivatives(Scene):
    
    def construct(self):
        coefficients,powers,function_text,min,max=gd.get_input()
                    
                
        
        final_coefficients,final_powers,null_points,extreme_points,turning_points,zeros_x_coords=gd.create_functions(coefficients,powers)
        # print(final_coefficients)
        # print(final_powers)
        # print(zeros_x_coords)
        # print(extreme_points)
        # print(turning_points)
        
        x_val,y_val,x_step,y_step,ax,x_val2,y_val2=gd.size_axes(min,max)

        
        # define a bunch of starting variables
        self.add(ax)
       
        curves,colors,texts,zeros,hiding_rects,longest_widths,tects,final_ranges,ze=gd.starting_variables()
        self.add(ze)
        for i in range(0,3): # Draw Functions and Zeros (goes through all three functions)
           
            coefficients,powers,op,ranges,cur=gd.find_ranges(i,x_val,y_val,x_val2,y_val2)

            cur,final_ranges,curves,tec,tects,hiding_rects=gd.draw_graph(i,ranges,cur,ax,final_ranges,coefficients,powers,colors,curves,texts,op,tects,longest_widths,hiding_rects)
          
            hiding_rects,zero_v_group,points=gd.zeroes(i,colors,longest_widths,hiding_rects,ax,zeros)
            #add all of the above
            
            self.add(
                VGroup(*cur),
                texts[i],
                points,
                zero_v_group
            )
            if len(zeros) !=0:
                self.add(
                    
                    hiding_rects[1]
                )
       
        hiding_rects,extremes,extreme_labels,title,tu=gd.show_extremes(hiding_rects,colors,ax)
      
        hiding_rects,turns,turning_labels=gd.show_turns(hiding_rects,colors,ax)
      
        show_curves=gd.show_curvature(ax,x_val,x_val2)
     
        self.add(
            title,
            VGroup(*extreme_labels),
            VGroup(*extremes),
            tu,
            VGroup(*turning_labels),
            VGroup(*turns),
            VGroup(*show_curves),
            hiding_rects[0],
            hiding_rects[2],
            hiding_rects[3],


        )
   
    def final_function(self,x,co,po):
        #calculate function value at point x
        y=0
        for i in range(0,len(po)):
            if po[i]>=0:
                y=y+co[i]*pow(x,po[i])
        return y
   
