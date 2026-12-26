from pathlib import Path
import subprocess
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
p=Path(__file__).resolve().parent
base='''graph [bgcolor="#fffaf2", pad="0.30", nodesep="0.45", ranksep="0.55", dpi=150, labelloc="t", fontname="DejaVu Serif", fontsize=19, fontcolor="#533f4c"];
node [fontname="DejaVu Sans", fontsize=12, color="#a99087", fontcolor="#4a3841", penwidth=1.2, style=filled, fillcolor="#f3dbdf"];
edge [fontname="DejaVu Sans", fontsize=10, color="#78687e", fontcolor="#5f4c63", penwidth=1.25, arrowsize=0.7, labeldistance=1.65, labelangle=32];'''
def render(name,body,rank='TB'):
    dot=p/(name+'.dot')
    dot.write_text('digraph G {\n'+base+f'\nrankdir={rank};\n'+body+'\n}',encoding='utf8')
    subprocess.run(['dot','-Tpng',str(dot),'-o',str(p/(name+'.png'))],check=True)

render('01-use-case',r'''
label="USE CASE DIAGRAM\nNgười chơi và chức năng";
player [shape=plaintext,style="", label=<<TABLE BORDER="0" CELLBORDER="0"><TR><TD><FONT POINT-SIZE="23">◯</FONT></TD></TR><TR><TD><FONT POINT-SIZE="21">╱│╲</FONT></TD></TR><TR><TD><FONT POINT-SIZE="21">╱ ╲</FONT></TD></TR><TR><TD><B>Người chơi</B></TD></TR></TABLE>>];
subgraph cluster_game {
label="YENELUNE — Little Flower Shop"; style="rounded"; color="#c6aab3"; bgcolor="#fffcf8"; fontname="DejaVu Sans"; fontsize=15; margin=20;
node [shape=ellipse, fillcolor="#f4e1e5"];
setup [label="Cài đặt tiệm\n& ngôn ngữ"];
store [label="Quản lý giá bán\n& tồn kho"];
market [label="Đăng ký marketing"];
operate [label="Vận hành tiệm\n& hỗ trợ khách", fillcolor="#e4eddb"];
craft [label="Trồng & bó hoa\nFlower Studio", fillcolor="#e4eddb"];
gift [label="Chế tác quà\nGift Studio"];
ledger [label="Xem sổ kinh doanh"];
garden [label="Học tập\nMoon Garden"];
environment [label="Chọn thời gian\n& khí hậu"];
case [label="Giải business case"];
}
player -> {setup store market operate craft gift ledger garden environment case} [dir=none];
''','LR')
render('02-domain-class',r'''
label="UML CONCEPTUAL CLASS DIAGRAM\nMô hình đối tượng kinh doanh";
node [shape=record, style=filled, fillcolor="#f4e1e5", fontsize=12, margin="0.12,0.08"];
state [label="{GameState|day : number\lcoins : number\lhappy : number\lboost : boolean\lcaseDone : boolean\lhistory[]\llive\llast\l}",fillcolor="#e4ddee"];
product [label="{Product|name : string\lcost : number\lprice : number\lstock : number\lideal : number\l}"];
live [label="{LiveSession|token : string\lday : number\lclosing : boolean\lrevenue : number\lcogs : number\lmarketingCost : number\lhappyTotal : number\l}"];
cust [label="{CustomerRecord|id : string\ltype : number\lroll : number\lhelpWanted : boolean\ldone : boolean\lpurchased : boolean\l}",fillcolor="#e4eddb"];
ledger [label="{DailyLedger|day : number\lrevenue : number\lcogs : number\lfixed : number\lmarketingCost : number\lprofit : number\lvisits : number\lsold : number\l}",fillcolor="#fff1db"];
row [label="{SalesRow|name : string\licon : string\lqty : number\lrevenue : number\l}"];
state -> product [dir=both,arrowtail=diamond,arrowhead=none,taillabel="1",headlabel="5",label="products"];
state -> live [dir=both,arrowtail=diamond,arrowhead=none,taillabel="1",headlabel="0..1",label="live"];
state -> ledger [dir=both,arrowtail=diamond,arrowhead=none,taillabel="1",headlabel="0..*",label="history"];
live -> cust [dir=both,arrowtail=diamond,arrowhead=none,taillabel="1",headlabel="0..*",label="queue"];
live -> row [dir=both,arrowtail=diamond,arrowhead=none,taillabel="1",headlabel="5",label="rows"];
ledger -> row [arrowhead=none,label="rows",taillabel="1",headlabel="5"];
cust -> product [style=dashed,arrowhead=open,label="type index"];
live -> ledger [style=dashed,arrowhead=open,label="tổng kết ngày"];
''')
render('03-activity',r'''
label="ACTIVITY DIAGRAM\nHoạt động một ngày bán hàng";
node [shape=box,style="rounded,filled",fillcolor="#fff1db",margin="0.18,0.12"];
start [shape=circle,label="",width=.24,fixedsize=true,fillcolor="#533f4c",color="#533f4c"];
prepare [label="Chuẩn bị mở tiệm\nNhập hàng, chỉnh giá"];
ready [shape=diamond,style=filled, fillcolor="#e4ddee",label="Đến giờ, đã\nchuẩn bị, có hàng?"];
open [label="Mở phiên bán hàng\nSinh hàng chờ khách",fillcolor="#e4eddb"];
incoming [label="Khách vào, xem hàng\nvà được tư vấn nếu cần"];
buy [shape=diamond,style=filled, fillcolor="#e4ddee", label="Khách đồng ý mua\nvà còn hàng?"];
sell [label="Giữ hàng · gói · thanh toán\nCập nhật stock, xu, revenue",fillcolor="#e4eddb"];
reject [label="Không mua\nGhi điểm hài lòng",fillcolor="#f3dbdf"];
merge [shape=diamond,style=filled,label="",width=.25,height=.25,fixedsize=true,fillcolor="#e4ddee"];
next [shape=diamond,style=filled,fillcolor="#e4ddee",label="Đến giờ đóng\nhoặc kết thúc sớm?"];
close [label="Dừng nhận khách mới\nChờ xử lý khách bên trong"];
ledger [label="Tổng kết ledger\nLưu dữ liệu, ngày + 1",fillcolor="#f3dbdf"];
end [shape=doublecircle,label="",width=.31,fixedsize=true,fillcolor="#533f4c",color="#533f4c"];
start -> prepare -> ready;
ready -> prepare [label="chưa"];
ready -> open [label="có"];
open -> incoming -> buy;
buy -> sell [label="có"];
buy -> reject [label="không"];
sell -> merge;
reject -> merge;
merge -> next;
next -> incoming [label="không / còn khách",constraint=false];
next -> close [label="có"];
close -> ledger -> end;
''')
render('04-state-machine',r'''
label="STATE MACHINE DIAGRAM\nTrạng thái vận hành tiệm";
node [shape=box,style="rounded,filled",fillcolor="#fff1db",margin="0.20,0.17"];
start [shape=circle,label="",width=.25,fixedsize=true,fillcolor="#533f4c",color="#533f4c"];
closed [label="CLOSED\nKhông có phiên live",fillcolor="#f3dbdf"];
preparing [label="PREPARING\nprepStage = working/ready",fillcolor="#e4ddee"];
open [label="OPEN\nstate.live && !closing",fillcolor="#e4eddb"];
closing [label="CLOSING\nstate.live.closing",fillcolor="#fff1db"];
ledger [label="DAY COMPLETED\nfinishLiveDay()",fillcolor="#f3dbdf"];
start -> closed [label="setup hoàn thành"];
closed -> preparing [label="đến thời gian chuẩn bị"];
preparing -> open [label="đã sẵn sàng + đến giờ + có hàng"];
preparing -> closed [label="ngoài lịch chuẩn bị",constraint=false];
closed -> open [label="mở thủ công nếu lịch tắt\n[có hàng]",constraint=false];
open -> closing [label="đến giờ đóng / xác nhận đóng sớm"];
open -> ledger [label="phiên thủ công đã hết khách",constraint=false];
closing -> ledger [label="không còn khách cần xử lý"];
ledger -> closed [label="lưu, live = null, ngày + 1",constraint=false];
''')
# Draw the sequence diagram with actual vertical lifelines and explicit messages.
fig,ax=plt.subplots(figsize=(13.5,10.15),dpi=135)
fig.patch.set_facecolor('#fffaf2'); ax.set_facecolor('#fffaf2'); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis('off')
ax.text(50,97,'SEQUENCE DIAGRAM',ha='center',va='center',fontsize=23,family='DejaVu Serif',color='#533f4c',weight='bold')
ax.text(50,93,'Một giao dịch mua thành công — các thành phần trong game',ha='center',fontsize=12,color='#6e5c6e')
participants=['Khách hàng\n(simulated)','runCustomer()','Staff queue /\ndrainStaff()','settleCustomer()','Game state /\nsave()']
xs=[11,30,49,69,89]
for i,(x,label) in enumerate(zip(xs,participants)):
    ax.add_patch(FancyBboxPatch((x-8.5,84),17,6,boxstyle='round,pad=0.3,rounding_size=1.2',facecolor=['#f3dbdf','#e4ddee','#fff1db','#e4eddb','#f3dbdf'][i],edgecolor='#a99087',linewidth=1.1))
    ax.text(x,87,label,ha='center',va='center',fontsize=11,color='#4a3841')
    ax.plot([x,x],[84,8],color='#bba7b4',lw=1,ls=(0,(4,4)))
def msg(i,j,y,t,ret=False):
    x1,x2=xs[i],xs[j]
    ax.add_patch(FancyArrowPatch((x1,y),(x2,y),arrowstyle='-|>',mutation_scale=12,linewidth=1.1,color='#78687e',linestyle='--' if ret else '-'))
    ax.text((x1+x2)/2,y+1.15,t,ha='center',va='bottom',fontsize=10,color='#4a3841',bbox=dict(facecolor='#fffaf2',edgecolor='none',pad=.6))
msg(0,1,80,'1. Vào tiệm, xem hàng')
msg(1,2,73,'2. Cần tư vấn? (opt)')
msg(2,1,66,'3. Hoàn tất tư vấn',True)
# Selection note
ax.add_patch(FancyBboxPatch((15,52),30,10,boxstyle='round,pad=.4,rounding_size=.8',facecolor='#fff1db',edgecolor='#a99087',linewidth=1))
ax.text(30,57,'4. Kiểm tra giá/roll và stock\nNếu mua: giữ chỗ, lưu giá & giá vốn',ha='center',va='center',fontsize=10.2,color='#4a3841')
msg(1,2,48,'5. requestStaff(checkout)')
msg(2,3,40,'6. Gói, tính tiền, settle')
msg(3,4,33,'7. Cập nhật giao dịch',False)
ax.add_patch(FancyBboxPatch((77,23),21,7,boxstyle='round,pad=.4,rounding_size=.8',facecolor='#e4eddb',edgecolor='#a99087',linewidth=1))
ax.text(87.5,26.5,'Stock −1; coins,\nrevenue, COGS, save',ha='center',va='center',fontsize=9.5,color='#4a3841')
msg(3,2,20,'8. Kết quả thanh toán',True)
msg(2,1,15,'9. Hoàn thành job',True)
msg(1,0,10,'10. Khách ra khỏi tiệm',True)
ax.text(50,3.5,'Diễn giải luồng thành công; nhánh không mua được mô tả trong Activity Diagram.',ha='center',fontsize=11,color='#6e5c6e')
plt.savefig(p/'05-sequence.png',bbox_inches='tight',pad_inches=.2,facecolor=fig.get_facecolor())
plt.close(fig)
for f in sorted(p.glob('*.png')): print(f.name,Image.open(f).size)
