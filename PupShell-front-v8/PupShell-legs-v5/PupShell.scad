// 电子狗外壳 / 毫米。装配原点在旧底座底面中心，前方为 -Y。
// 默认打开整机。单件选择后 F6，F7 导出。STL 均已按打印方向摆放。
part = "assembly"; // [assembly,internals,hood,carrier,battery_lid,visor,leg_left,leg_right,ear_left,ear_right,servo_test,sg90_test,power_tray]
show_lower = true;
show_hardware = true;
yaw_L = 43; yaw_W = 22;              // 实测大舵机本体
yaw_gap = 0.35;                     // 每边装配余量
lug_pitch = 49; lug_row = 10;        // 大舵机安装耳图纸
lug_span = 55;                       // 图纸比例估算的安装耳总长，试片复核
lug_thick = 2.5;                    // 试装量：安装耳厚度
sg_L = 22.61; sg_W = 12.2; sg_pitch = 27.85;
oled_W = 35.4; oled_H = 33.5;
pack_L = 67; pack_W = 36; pack_H = 18;
pack_wire = 18;                     // 两端共计的引线空间
$fn = 40;
E = 0.04;
roof = 84;                         // 减高上盖，主体顶面；V2 为 98
servo_seat = 94;                   // 凸台上的安装套承托面；V2 为 108
yaw_H = 42;                         // 实测完整高度，保守全部向内计入
pcb_top = 27.1;
dev_stack_H = 18;                   // 自载板上表面起的插接总高
power_L = 68; power_W = 44; power_H = 12; // 用户提供的龙邱多 V3.1 模块图纸
powerY = -29;
trayZ = 50;
power_boardZ = trayZ+5.4;
echo("Development stack top",pcb_top+dev_stack_H);
echo("Servo lower datum",servo_seat-yaw_H);
echo("Vertical gap",servo_seat-yaw_H-pcb_top-dev_stack_H);
panY = 14;
hipX = 61;
hipZ = 11;
hipYs = [-38,38];
legAxisOffset = -5.5;               // SG90 输出轴距本体中心，按实物微调
legStart = hipX + 12.6;             // 原配舵盘安装面，试配
frontY = -82.2; faceZ = 48;
ink = "#233841"; clay = "#C36B4E"; ivory = "#F4E9D6"; dark = "#374F56";
packIn = [pack_W+2, pack_L+pack_wire, pack_H+2];
module rr(w,l,r) { offset(r=r) square([w-2*r,l-2*r],center=true); }
module slab(w,l,r,z,h,y=0) { translate([0,y,z]) linear_extrude(h) rr(w,l,r); }
module centered(x,y,z,w,l,h) { translate([x-w/2,y-l/2,z]) cube([w,l,h]); }
module hole(x,y,z,d,h) {translate([x,y,z]) cylinder(d=d,h=h);}
module layerpair(a,b) {hull() {slab(a[0],a[1],a[2],a[3],.1,a[4]);slab(b[0],b[1],b[2],b[3],.1,b[4]);}}
module loft(rows) {for(i=[0:len(rows)-2]) layerpair(rows[i],rows[i+1]);}
module bolts() {for(x=[-44,44],y=[-55,55]) translate([x,y,0]) children();}
module hips() {for(s=[-1,1],y=hipYs) translate([0,y,hipZ]) scale([s,1,1]) children();}
module alongX(x,y,z) {translate([x,y,z]) rotate([0,90,0]) children();}
module face_axes() {multmatrix([[1,0,0,0],[0,0,1,frontY],[0,1,0,faceZ],[0,0,0,1]]) children();}
module foot_rail() {
 difference() {
  union(){
   slab(91,132,11,-2.6,26.6);
   bolts() translate([0,0,-2.6]) cylinder(r=5.2,h=26.6);
  }
  // the original lower drops through; its corner feet land on the lower ledge
  translate([0,0,-.01]) linear_extrude(25) rr(81.1,121.1,5);
  slab(72,112,6,-3,4);
 }
}
// Hip modules are open on the inner face; cables travel above or below the lower.
module hip_pod() {
 difference() {
  hull() {
   alongX(42.5,0,0) linear_extrude(2) rr(24,43,7);
   alongX(hipX-2.8,0,0) linear_extrude(2.8) rr(21,38.5,6);
  }
  alongX(41,0,0) linear_extrude(hipX-40) square([sg_W+.65,sg_L+.65],center=true);
  for(v=[-sg_pitch/2,sg_pitch/2]) alongX(hipX-8,v,0) cylinder(d=1.7,h=9);
  // wire exits out of rear case into an open trench in top of shoulder
  centered(46,8,0,8,14,14);
 }
}
module batt_screws() {for(x=[-23,23],y=[-35,35]) translate([x,y,0]) children();}
module battery_well() {
 difference(){
  union(){
   slab(packIn[0]+5,packIn[1]+5,4,-packIn[2]-2,packIn[2]+2.2);
   batt_screws() translate([0,0,-packIn[2]-2]) cylinder(d=9,h=packIn[2]+2.2);
   // transverse ties join the well to the carrier on both sides
   for(y=[-35,35]) centered(0,y,-2.6,87,8,2.6);
  }
  // open below, upper retaining bridges protect against the original lower
  centered(0,0,-packIn[2]-3,packIn[0],packIn[1],packIn[2]+1.3);
  for(y=[-packIn[1]/2+5,packIn[1]/2-5]) centered(0,y,-4,19,9,6);
  batt_screws() translate([0,0,-packIn[2]-2.1]) cylinder(d=2.45,h=9);
 }
}
module carrier(){
 difference() {
  union(){foot_rail();hips() hip_pod();battery_well();}
  hips() alongX(43.5,0,0) linear_extrude(19)
   square([sg_W+.65,sg_L+.65],center=true);
  bolts() {
   translate([0,0,-3]) cylinder(d=3.35,h=28);
   translate([0,0,-2.7]) cylinder(d=6.3,h=21.5); // screw head entered from below
  }
  // route SG90 leads around original base edges to the electronics bay
  for(x=[-42.8,42.8],y=hipYs) centered(x,y+7,7,4,12,20);
 }
}
module lid(){
 difference(){
  union(){slab(packIn[0]+5,packIn[1]+5,4,0,2.4);
   batt_screws() cylinder(d=9,h=2.4);}
  batt_screws() translate([0,0,-.1]) cylinder(d=3.3,h=3);
 }
}
module outer() {loft([[95,138,11,24,-2],[100,144,15,32,-5],[100,146,16,60,-6],[95,141,16,72,-6],[83,125,14,roof-.1,-4]]);}
module inner() {loft([[89,132,9,23,-2],[94,138,13,32,-5],[94,140,14,60,-6],[89,135,14,71,-6],[79,121,12,roof-3.1,-4]]);}
// Ear plates sit proud of the upper side walls. Both screws enter from inside.
module ear_pose(s){
 multmatrix([[0,0,s,50.25*s],[1,0,0,-33],[0,1,0,63],[0,0,0,1]]) children();
}
module ear_outline(){
 hull(){
  translate([-8,14]) circle(r=6);
  translate([-7,17]) circle(r=5.4);
  translate([4,10]) circle(r=7.5);
  translate([8,-10]) circle(r=6.5);
  translate([6,-14.5]) circle(r=4.8);
  translate([-4,-7]) circle(r=5.5);
 }
}
module ear_detail(){
 hull(){
  translate([-6,12]) circle(r=2.5);
  translate([0,5]) circle(r=3.3);
  translate([4,-8]) circle(r=2.8);
 }
}
module ear_panel(){
 difference(){
  union(){
   linear_extrude(1.5) ear_outline();
   hull(){
    translate([0,0,1.4]) linear_extrude(.1) ear_outline();
    translate([.6,-.5,4.4]) linear_extrude(.2) offset(delta=-2.2) ear_outline();
   }
  }
  for(y=[-4,4]) hole(y,0,-.1,2.05,3.7);
  translate([0,0,3.65]) linear_extrude(2) ear_detail();
 }
}
module big_cut(z,h){
 centered(0,panY,z,yaw_L+2*yaw_gap,yaw_W+2*yaw_gap,h);
 // a small channel for the lead where it exits near the bottom
 centered(-yaw_L/2,panY+4,z,4,7,h);
}
// Original metal mounting sleeve lands on this raised platform.
// The four printed screw bosses are sized for M2.5 plastic tapping screws.
module sleeve_holes(z,h,d) {
 for(x=[-lug_pitch/2,lug_pitch/2],y=[panY-lug_row/2,panY+lug_row/2])
  hole(x,y,z,d,h);
}
module pan_features(screw_d=2.05) {
 difference(){
  union(){
   hull(){
    slab(76,44,7,roof-3,.1,panY);
    slab(68,36,5,servo_seat-3,3,panY);
   }
   sleeve_holes(servo_seat-12,12,7.0);
  }
  big_cut(roof-5,servo_seat-roof+7);
   sleeve_holes(servo_seat-12.1,12.3,screw_d);
 }
}
module power_positions(){
 for(x=[-41,41],y=[powerY-17,powerY+17]) translate([x,y,0]) children();
}
module power_supports(){
 for(x=[-41,41],y=[powerY-17,powerY+17]) translate([x,y,0]) hull(){
  translate([0,0,trayZ+2.4]) cylinder(d=8.5,h=7);
  translate([sign(x)*7,0,trayZ+17]) cylinder(d=7,h=2);
 }
}
module power_tray(){
 difference(){
  union(){
   slab(84,48,4,0,2.4);
   for(x=[-41,41],y=[-17,17]) hole(x,y,0,8.5,2.4);
   // Four 3 mm insulating standoffs use the supplied 61 x 37 mm hole pattern.
   for(x=[-30.5,30.5],y=[-18.5,18.5]) hole(x,y,2.3,7,3.1);
  }
  for(x=[-41,41],y=[-17,17]) hole(x,y,-.1,3.3,3);
  for(x=[-30.5,30.5],y=[-18.5,18.5]) hole(x,y,-.1,3.3,5.6);
  for(x=[-26,26],y=[-20,20]) translate([x,y,-.1]) linear_extrude(3) rr(12,3.2,1);
  for(x=[-30,-15,0,15,30]) centered(x,0,-.1,7,20,3);
 }
}
module hood(){
 difference(){
  union(){
   difference(){outer();inner();
    big_cut(roof-7,servo_seat-roof+9);
    for(x=[-lug_pitch/2,lug_pitch/2],y=[panY-lug_row/2,panY+lug_row/2])
     hole(x,y,roof-8,3.2,10);
    // access to the front module and connector. Bosses remain outside the opening.
    centered(0,-74,27.4,43,23,41.2);
   }
   bolts() hull(){
    translate([0,0,24]) cylinder(d=9.6,h=9);
    translate([0,0,35]) cylinder(d=6.5,h=1);
   }
   // retention pads hold original part down at the side margins
   for(s=[-1,1],y=[-29,29]) centered(s*42,y,24,8,8,3);
   for(s=[-1,1]) ear_pose(s) for(y=[-4,4]) hole(y,0,-6.5,7,6.5);
    pan_features(2.5);  // 原金属固定套四孔，49 x 10 孔距，孔径 2.5
   power_supports();
   // lugs touch side walls of the front service opening and carry the visor screws
   face_axes() for(s=[-1,1]) hull(){
    translate([s*31,0,3.02]) cylinder(d=10,h=6);
    translate([s*36,0,8]) cylinder(d=10,h=2.5);
   }
  }
  power_positions() translate([0,0,trayZ-.1]) cylinder(d=2.45,h=10);
  bolts() translate([0,0,23.8]) cylinder(d=2.48,h=10);
  face_axes() for(s=[-1,1]) hole(s*31,0,2.8,2.48,8.2);
  for(s=[-1,1]){
   ear_pose(s) for(y=[-4,4]) hole(y,0,-11,2.65,12);
   for(y=[11,20,29]) translate([s*49,y,51])
    rotate([0,90,0]) rotate([0,24,0]) rotate([0,0,-23])
     linear_extrude(14,center=true) rr(12.5,2.9,1.35);
  }
  // camera cable to top of body, offset from the output shaft and flange
  translate([0,panY+29,roof-8]) linear_extrude(12) rr(17,7,2);
  // rounded rear vents and rear cable opening
  for(x=[-29,-19,-9,9,19,29]) translate([x,65,47]) rotate([90,0,0])
   linear_extrude(12,center=true) rr(3,16,1.3);
  translate([0,63,32]) rotate([90,0,0]) linear_extrude(14,center=true) rr(18,8,2);
 }
}
module visor_shape(){
 hull(){
  for(s=[-1,1]){
   translate([s*27,10]) circle(r=12);
   translate([s*24,-9]) circle(r=10.5);
  }
 }
}
module oled_springs(){
 for(s=[-1,1]) {
  // Perimeter pads touch bare PCB corners. Glass clears mask by 0.45 mm.
  for(v=[-1,1]) centered(s*(oled_W/2-2.3),v*(oled_H/2-2.1),2.85,3.4,3.7,2.0);
  // fixed guides along top / bottom board edges
  for(v=[-1,1]) centered(s*12,v*(oled_H/2+.9),2.85,7,1.45,4.1);
  translate([s*(oled_W/2+.98),0,0]) {
   centered(0,-10,2.85,1.55,4.5,4.8);
   centered(0,-2,3.45,1.55,17,4.2);
   hull(){
    centered(-s*.29,5.4,6.30,2.12,3.2,.5);
    centered(0,5.4,7.9,1.5,3.2,.3);
   }
  }
 }
}
module visor(){
 difference(){
  union(){
   linear_extrude(3) visor_shape(); oled_springs();
  }
   // Clear the full 29.42 x 14.70 active display even if the board is flipped.
   // The former 17 mm rear aperture could mask the upper pixels after assembly.
   hull(){slab(34.0,24.0,1,-.1,.1,0);slab(33.0,24.0,1,2.95,.2,0);}
  for(s=[-1,1]) {hole(s*31,0,-.1,3.3,4);hole(s*31,0,-.1,5.7,1.5);}
  // Three small whisker dots on each cheek
  for(s=[-1,1],q=[[22,-5],[25,-7],[20,-8]]) hole(s*q[0],q[1],-.1,1.8,.95);
  // rounded trapezoidal nose detail below the screen
   hull(){for(x=[-3,3]) hole(x,-15.7,-.1,2.8,1.15);hole(0,-17.2,-.1,2.6,1.15);}
 }
}
// Flat-printed limb. The stock single-arm horn fits into the deeper inside pocket.
// Rounded foot is about 5 mm lower than V2 and has small grip bumps on its tread.
module leg(){
 difference(){
  union(){
   hull(){cylinder(r=10,h=6);translate([5,-23,0]) cylinder(r=7.4,h=5.8);}
    hull(){translate([5,-23,0]) cylinder(r=7.4,h=5.8);translate([-2,-43.5,0]) cylinder(r=6.3,h=7);}
    hull(){translate([-2,-43.5,0]) cylinder(r=6.3,h=7);translate([-6,-47.65,0]) cylinder(r=7,h=7);}
    // Seven rounded ribs project slightly from the curved ground-contact edge.
    for(a=[210:22:342])
      translate([-6+6.6*cos(a),-47.65+6.6*sin(a),.25]) cylinder(d=2,h=6.5);
  }
   // Recess opens towards the servo horn; a 1.5 mm front web replaces 3.85 mm.
   hull(){hole(0,0,1.5,9.3,7); hole(1,-13.5,1.5,6.4,7);}
   // One elongated oval slot replaces the central bore and two misaligned holes.
   hull(){hole(0,1,-.1,4.2,9); hole(1,-12,-.1,4.2,9);}
 }
}
module ref_lower(){
 multmatrix([[0,0,-1,40],[-1,0,0,60],[0,1,0,0],[0,0,0,1]])
  import("reference/lower.stl",convexity=10);
}
module in_place_leg(s,y){
 // local X runs fore/aft, Y points up, recess opens toward servo
 multmatrix([[0,0,-s,s*(legStart+6)],[1,0,0,y+legAxisOffset],[0,1,0,hipZ],[0,0,0,1]]) children();
}
module hardware(){
 color("#437468") translate([5.5,3.0,25.5]) linear_extrude(1.6) rr(60,100,2);
 color("#4E82A6") centered(0,0,-20,pack_W,pack_L,pack_H);
 // Full-board clearance envelope covers both 20-pin socket rows and the USB connector.
 color([.65,.24,.18,.35]) centered(5.5,3,pcb_top,60,100,dev_stack_H);
 color("#43494C") centered(0,panY,servo_seat-yaw_H,yaw_L,yaw_W,yaw_H);
 color("#43494C") centered(0,panY,servo_seat,lug_span,19.6,lug_thick);
 color("#92928A") translate([10,panY,servo_seat+4]) cylinder(d=20,h=4);
 color([.32,.55,.72,.55]) centered(0,powerY,power_boardZ,power_L,power_W,power_H);
 color("#345B84") hips() alongX(hipX-15.6,0,0) linear_extrude(22.1) square([sg_W,sg_L],center=true);
 color("#C8CBC4") for(s=[-1,1],y=hipYs) alongX(s>0?hipX+6:-legStart,y+legAxisOffset,hipZ) cylinder(d=6,h=6.6);
 face_axes(){
  color("#19483F") centered(0,0,4.85,oled_W,oled_H,1.2);
   color("#17292D") centered(0,0,3.45,34.5,22.4,1.4);
  color("#9BE7CA") for(x=[-7,7]) translate([x,2.05,3.38]) linear_extrude(.10) rr(3.8,6.6,1.8);
 }
}
module assembly(closed=true){
 color(dark) carrier();color(dark) translate([0,powerY,trayZ]) power_tray();if(closed) color(ivory) hood();color(ink) face_axes() visor();
 color(dark) translate([0,0,-packIn[2]-4.4]) lid();
 for(s=[-1,1]){
  if(closed) color(clay) ear_pose(s) ear_panel();
   for(y=hipYs) color(clay) in_place_leg(s,y) {
     if(s<0) leg(); else mirror([1,0,0]) leg();
   }}
 if(show_lower) color("#B5AEA0") ref_lower();
 if(show_hardware) hardware();
}
if(part=="assembly") assembly();
else if(part=="internals") assembly(false);
else if(part=="hood") translate([0,0,-24]) hood();
else if(part=="carrier") translate([0,0,packIn[2]+2]) carrier();
else if(part=="battery_lid") lid();
else if(part=="visor") visor();
else if(part=="leg_left") leg();
else if(part=="leg_right") mirror([1,0,0]) leg();
else if(part=="ear_left") ear_panel();
else if(part=="ear_right") mirror([1,0,0]) ear_panel();
else if(part=="servo_test") translate([0,-panY,-roof+3]) pan_features();
else if(part=="power_tray") power_tray();


else if(part=="sg90_test") translate([0,0,hipX]) rotate([0,90,0])
 intersection(){hip_pod();centered(53,0,-12,17.2,44,25);}



