import re

string = """For M5|Adr   348|TO  Start-Line      aHQQH     2|                      |                      |                      |
For M5|Adr   349|KD1 K7SIDM41                  2|                      |                      |Z         0.00000 m   |
For M5|Adr   350|KD1 K7SIDM41     16.0 C   3   2|Rb        0.52016 m   |HD         20.863 m   |                      |
For M5|Adr   351|KD1     SI25     16.0 C   3   2|Rf        0.58839 m   |HD         20.920 m   |                      | 
For M5|Adr   352|KD1     SI25     16.0 C   3   2|Rf        0.58836 m   |HD         20.921 m   |                      | 
For M5|Adr   353|KD1 K7SIDM41     16.0 C   3   2|Rb        0.52017 m   |HD         20.863 m   |                      | 
For M5|Adr   354|KD1     SI25     16.0 C       2|                      |                      |Z        -0.06821 m   | 
For M5|Adr   355|KD1 K7SIDM41     26.0 C   3   2|Rb        0.52021 m   |HD         20.864 m   |                      | 
For M5|Adr   356|KD1     SI25     25.0 C   3   2|Rf        0.58841 m   |HD         20.920 m   |                      | 
For M5|Adr   357|KD1     SI25     25.0 C   3   2|Rf        0.58838 m   |HD         20.920 m   |                      | 
For M5|Adr   358|KD1 K7SIDM41     25.0 C   3   2|Rb        0.52020 m   |HD         20.864 m   |                      | 
For M5|Adr   359|KD1     SI25     25.0 C       2|                      |                      |Z        -0.06819 m   | 
For M5|Adr   360|KD1      SI7     14.0 C   3   2|Rf        0.38756 m   |HD         24.309 m   |                      | 
For M5|Adr   361|KD1     SI25     13.0 C   3   2|Rb        0.36368 m   |HD         24.371 m   |                      | 
For M5|Adr   362|KD1     SI25     13.0 C   3   2|Rb        0.36364 m   |HD         24.373 m   |                      | 
For M5|Adr   363|KD1      SI7     13.0 C   3   2|Rf        0.38759 m   |HD         24.312 m   |                      | 
For M5|Adr   364|KD1      SI7     13.0 C       2|                      |                      |Z        -0.09213 m   | 
For M5|Adr   365|KD1      SI7     23.0 C   3   2|Rf        0.38760 m   |HD         24.310 m   |                      | 
For M5|Adr   366|KD1     SI25     23.0 C   3   2|Rb        0.36358 m   |HD         24.374 m   |                      | 
For M5|Adr   367|KD1     SI25     23.0 C   3   2|Rb        0.36365 m   |HD         24.380 m   |                      | 
For M5|Adr   368|KD1      SI7     23.0 C   3   2|Rf        0.38760 m   |HD         24.313 m   |                      | 
For M5|Adr   369|KD1      SI7     23.0 C       2|                      |                      |Z        -0.09217 m   | 
For M5|Adr   370|KD1      SI7     11.0 C   3   2|Rb        1.10935 m   |HD         26.228 m   |                      | 
For M5|Adr   371|KD1       40     11.0 C   3   2|Rf        0.57467 m   |HD         26.273 m   |                      | 
For M5|Adr   372|KD1       40     11.0 C   3   2|Rf        0.57463 m   |HD         26.270 m   |                      | 
For M5|Adr   373|KD1      SI7     11.0 C   3   2|Rb        1.10945 m   |HD         26.220 m   |                      | 
For M5|Adr   374|KD1       40     11.0 C       2|                      |                      |Z         0.44262 m   | 
For M5|Adr   375|KD1      SI7     21.0 C   3   2|Rb        1.10938 m   |HD         26.242 m   |                      | 
For M5|Adr   376|KD1       40     21.0 C   3   2|Rf        0.57470 m   |HD         26.279 m   |                      | 
For M5|Adr   377|KD1       40     20.0 C   3   2|Rf        0.57469 m   |HD         26.274 m   |                      | 
For M5|Adr   378|KD1      SI7     20.0 C   3   2|Rb        1.10950 m   |HD         26.229 m   |                      | 
For M5|Adr   379|KD1       40     20.0 C       2|                      |                      |Z         0.44257 m   | 
For M5|Adr   380|KD1   17.2-5     10.0 C   3   2|Rf        1.45682 m   |HD          9.011 m   |                      | 
For M5|Adr   381|KD1       40     10.0 C   3   2|Rb        1.20952 m   |HD          9.003 m   |                      | 
For M5|Adr   382|KD1       40     10.0 C   3   2|Rb        1.20944 m   |HD          9.006 m   |                      | 
For M5|Adr   383|KD1   17.2-5     10.0 C   3   2|Rf        1.45673 m   |HD          9.010 m   |                      | 
For M5|Adr   384|KD1   17.2-5     10.0 C       2|                      |                      |Z         0.19533 m   | 
For M5|Adr   385|KD1   17.2-5     20.0 C   3   2|Rf        1.45670 m   |HD          9.010 m   |                      | 
For M5|Adr   386|KD1       40     20.0 C   3   2|Rb        1.20942 m   |HD          9.005 m   |                      | 
For M5|Adr   387|KD1       40     20.0 C   3   2|Rb        1.20937 m   |HD          9.005 m   |                      | 
For M5|Adr   388|KD1   17.2-5     20.0 C   3   2|Rf        1.45662 m   |HD          9.011 m   |                      | 
For M5|Adr   389|KD1   17.2-5     20.0 C       2|                      |                      |Z         0.19531 m   | 
For M5|Adr   390|KD1   17.2-5     1-1.0 C  3   2|Rb        0.89273 m   |HD         19.491 m   |                      | 
For M5|Adr   391|KD1       42     1-1.0 C  3   2|Rf        1.44853 m   |HD         19.586 m   |                      | 
For M5|Adr   392|KD1       42     1-1.0 C  3   2|Rf        1.44854 m   |HD         19.586 m   |                      | 
For M5|Adr   393|KD1   17.2-5     1-1.0 C  3   2|Rb        0.89280 m   |HD         19.490 m   |                      | 
For M5|Adr   394|KD1       42     1-1.0 C      2|                      |                      |Z        -0.36044 m   | 
For M5|Adr   395|KD1   17.2-5     2-1.0 C  3   2|Rb        0.89276 m   |HD         19.491 m   |                      | 
For M5|Adr   396|KD1       42     2-1.0 C  3   2|Rf        1.44859 m   |HD         19.586 m   |                      | 
For M5|Adr   397|KD1       42     2-1.0 C  3   2|Rf        1.44864 m   |HD         19.581 m   |                      | 
For M5|Adr   398|KD1   17.2-5     2-1.0 C  3   2|Rb        0.89278 m   |HD         19.492 m   |                      | 
For M5|Adr   399|KD1       42     2-1.0 C      2|                      |                      |Z        -0.36054 m   | 
For M5|Adr   400|KD1  PEODM14     1-1.0 C  3   2|Rf        0.11373 m   |HD         16.329 m   |                      | 
For M5|Adr   401|KD1       42     1-1.0 C  3   2|Rb        1.26808 m   |HD         16.456 m   |                      | 
For M5|Adr   402|KD1       42     1-1.0 C  3   2|Rb        1.26800 m   |HD         16.458 m   |                      | 
For M5|Adr   403|KD1  PEODM14     1-1.0 C  3   2|Rf        0.11367 m   |HD         16.331 m   |                      | 
For M5|Adr   404|KD1  PEODM14     1-1.0 C      2|                      |                      |Z         0.79390 m   | 
For M5|Adr   405|KD1  PEODM14     2-1.0 C  3   2|Rf        0.11363 m   |HD         16.331 m   |                      | 
For M5|Adr   408|KD1       42     2-1.0 C  3   2|Rb        1.26798 m   |HD         16.452 m   |                      | 
For M5|Adr   409|KD1       42     2-1.0 C  3   2|Rb        1.26792 m   |HD         16.455 m   |                      | 
For M5|Adr   410|KD1  PEODM14     2-1.0 C  3   2|Rf        0.11363 m   |HD         16.331 m   |                      | 
For M5|Adr   411|KD1  PEODM14     2-1.0 C      2|                      |                      |Z         0.79378 m   | 
For M5|Adr   412|KD1  PEODM14     1-2.0 C  3   2|Rb        0.59182 m   |HD         12.600 m   |                      | 
For M5|Adr   413|KD1       44     1-2.0 C  3   2|Rf        1.17395 m   |HD         12.516 m   |                      | 
For M5|Adr   414|KD1       44     1-2.0 C  3   2|Rf        1.17395 m   |HD         12.515 m   |                      | 
For M5|Adr   415|KD1  PEODM14     1-2.0 C  3   2|Rb        0.59182 m   |HD         12.601 m   |                      | 
For M5|Adr   416|KD1       44     1-2.0 C      2|                      |                      |Z         0.21177 m   | 
For M5|Adr   417|KD1  PEODM14     2-2.0 C  3   2|Rb        0.59176 m   |HD         12.601 m   |                      | 
For M5|Adr   418|KD1       44     2-2.0 C  3   2|Rf        1.17400 m   |HD         12.512 m   |                      | 
For M5|Adr   419|KD1       44     2-2.0 C  3   2|Rf        1.17392 m   |HD         12.516 m   |                      | 
For M5|Adr   420|KD1  PEODM14     2-2.0 C  3   2|Rb        0.59171 m   |HD         12.600 m   |                      | 
For M5|Adr   421|KD1       44     2-2.0 C      2|                      |                      |Z         0.21155 m   | 
For M5|Adr   422|KD1     DM11     1-2.0 C  3   2|Rf        0.70831 m   |HD          6.503 m   |                      | 
For M5|Adr   423|KD1       44     1-2.0 C  3   2|Rb        1.58161 m   |HD          6.411 m   |                      | 
For M5|Adr   424|KD1       44     1-2.0 C  3   2|Rb        1.58152 m   |HD          6.417 m   |                      | 
For M5|Adr   425|KD1     DM11     1-2.0 C  3   2|Rf        0.70829 m   |HD          6.505 m   |                      | 
For M5|Adr   426|KD1     DM11     1-2.0 C      2|                      |                      |Z         1.08503 m   | 
For M5|Adr   427|KD1     DM11     2-2.0 C  3   2|Rf        0.70828 m   |HD          6.504 m   |                      | 
For M5|Adr   428|KD1       44     2-2.0 C  3   2|Rb        1.58158 m   |HD          6.410 m   |                      | 
For M5|Adr   429|KD1       44     2-2.0 C  3   2|Rb        1.58155 m   |HD          6.412 m   |                      | 
For M5|Adr   430|KD1     DM11     2-2.0 C  3   2|Rf        0.70829 m   |HD          6.504 m   |                      | 
For M5|Adr   431|KD1     DM11     2-2.0 C      2|                      |                      |Z         1.08483 m   | 
For M5|Adr   432|KD1     DM11     1-2.0 C  3   2|Rb        0.78229 m   |HD         13.844 m   |                      | 
For M5|Adr   433|KD1       45     1-2.0 C  3   2|Rf        1.78671 m   |HD         13.890 m   |                      | 
For M5|Adr   434|KD1       45     1-2.0 C  3   2|Rf        1.78674 m   |HD         13.890 m   |                      | 
For M5|Adr   435|KD1     DM11     1-2.0 C  3   2|Rb        0.78223 m   |HD         13.843 m   |                      | 
For M5|Adr   436|KD1       45     1-2.0 C      2|                      |                      |Z         0.08057 m   | 
For M5|Adr   437|KD1     DM11     2-2.0 C  3   2|Rb        0.78222 m   |HD         13.843 m   |                      | 
For M5|Adr   438|KD1       45     2-2.0 C  3   2|Rf        1.78678 m   |HD         13.888 m   |                      | 
For M5|Adr   439|KD1       45     2-2.0 C  3   2|Rf        1.78672 m   |HD         13.890 m   |                      | 
For M5|Adr   440|KD1     DM11     2-2.0 C  3   2|Rb        0.78225 m   |HD         13.843 m   |                      | 
For M5|Adr   441|KD1       45     2-2.0 C      2|                      |                      |Z         0.08032 m   | 
For M5|Adr   442|KD1     DM24     1-2.0 C  3   2|Rf        0.70353 m   |HD         23.059 m   |                      | 
For M5|Adr   443|KD1       45     1-2.0 C  3   2|Rb        1.43374 m   |HD         22.978 m   |                      | 
For M5|Adr   444|KD1       45     1-2.0 C  3   2|Rb        1.43366 m   |HD         22.985 m   |                      | 
For M5|Adr   445|KD1     DM24     1-2.0 C  3   2|Rf        0.70361 m   |HD         23.057 m   |                      | 
For M5|Adr   446|KD1     DM24     1-2.0 C      2|                      |                      |Z         0.81070 m   | 
For M5|Adr   447|KD1     DM24     2-2.0 C  3   2|Rf        0.70358 m   |HD         23.060 m   |                      | 
For M5|Adr   448|KD1       45     2-2.0 C  3   2|Rb        1.43369 m   |HD         22.980 m   |                      | 
For M5|Adr   449|KD1       45     2-2.0 C  3   2|Rb        1.43369 m   |HD         22.979 m   |                      | 
For M5|Adr   450|KD1     DM24     2-2.0 C  3   2|Rf        0.70357 m   |HD         23.061 m   |                      | 
For M5|Adr   451|KD1     DM24     2-2.0 C      2|                      |                      |Z         0.81043 m   | 
For M5|Adr   452|KD1     DM24     1-2.0 C  3   2|Rb        0.88118 m   |HD          3.482 m   |                      | 
For M5|Adr   453|KD1       47     1-2.0 C  3   2|Rf        0.19715 m   |HD          3.648 m   |                      | 
For M5|Adr   454|KD1       47     1-1.0 C  3   2|Rf        0.19714 m   |HD          3.649 m   |                      | 
For M5|Adr   455|KD1     DM24     1-1.0 C  3   2|Rb        0.88117 m   |HD          3.486 m   |                      | 
For M5|Adr   456|KD1       47     1-1.0 C      2|                      |                      |Z         1.49473 m   | 
For M5|Adr   457|KD1     DM24     2-1.0 C  3   2|Rb        0.88116 m   |HD          3.486 m   |                      | 
For M5|Adr   458|KD1       47     2-1.0 C  3   2|Rf        0.19713 m   |HD          3.650 m   |                      | 
For M5|Adr   459|KD1       47     2-2.0 C  3   2|Rf        0.19713 m   |HD          3.650 m   |                      | 
For M5|Adr   460|KD1     DM24     2-2.0 C  3   2|Rb        0.88110 m   |HD          3.481 m   |                      | 
For M5|Adr   461|KD1       47     2-2.0 C      2|                      |                      |Z         1.49443 m   | 
For M5|Adr   462|KD1      DM1     1-2.0 C  3   2|Rf        0.77235 m   |HD         12.806 m   |                      | 
For M5|Adr   463|KD1       47     1-2.0 C  3   2|Rb        0.35511 m   |HD         12.754 m   |                      | 
For M5|Adr   464|KD1       47     1-2.0 C  3   2|Rb        0.35511 m   |HD         12.752 m   |                      | 
For M5|Adr   465|KD1      DM1     1-2.0 C  3   2|Rf        0.77222 m   |HD         12.809 m   |                      | 
For M5|Adr   466|KD1      DM1     1-2.0 C      2|                      |                      |Z         1.07755 m   | 
For M5|Adr   467|KD1      DM1     2-2.0 C  3   2|Rf        0.77220 m   |HD         12.809 m   |                      | 
For M5|Adr   468|KD1       47     2-2.0 C  3   2|Rb        0.35506 m   |HD         12.750 m   |                      | 
For M5|Adr   469|KD1       47     2-2.0 C  3   2|Rb        0.35502 m   |HD         12.751 m   |                      | 
For M5|Adr   470|KD1      DM1     2-2.0 C  3   2|Rf        0.77213 m   |HD         12.810 m   |                      | 
For M5|Adr   471|KD1      DM1     2-2.0 C      2|                      |                      |Z         1.07731 m   | 
For M5|Adr   472|KD1      DM1     1            2|Sh        1.07755 m   |dz       -0.00024 m   |Z         1.07731 m   | 
For M5|Adr   473|KD2      DM1     1 12         2|Db         188.49 m   |Df         188.85 m   |Z         1.07755 m   | 
For M5|Adr   474|KD1      DM1     2            2|Sh        1.07731 m   |dz        0.00000 m   |Z         1.07731 m   | 
For M5|Adr   475|KD2      DM1     2 12         2|Db         188.49 m   |Df         188.86 m   |Z         1.07731 m   | 
For M5|Adr   476|TO  End-Line                  2|                      |                      |                      |
"""

pattern = r"For.*?\|TO.*?Start-Line.*?End-Line(?:.*?\|){4}"

res = re.search(pattern, '\n'.join(string.split('\n')[1:]), re.DOTALL)
print(
    f"res is {res}"
)
