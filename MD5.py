import os

# ===== MÀU =====
RED="\033[91m"
BLUE="\033[94m"
GREEN="\033[92m"
YELLOW="\033[93m"
CYAN="\033[96m"
MAGENTA="\033[95m"
WHITE="\033[97m"
RESET="\033[0m"

history=[]

# ===== THỐNG KÊ DỰ ĐOÁN =====
stats={
    "tx":[0,0],
    "cl":[0,0],
    "hc":[0,0],
    "rh":[0,0]
}

last_prediction=None

# ===== CLEAR =====
def clear():
    print("\033c",end="")

# ===== LOGO =====
def logo():

    print(GREEN+"""
 ██████╗ █████╗ ███████╗██╗███╗   ██╗ ██████╗
██╔════╝██╔══██╗██╔════╝██║████╗  ██║██╔═══██╗
██║     ███████║███████╗██║██╔██╗ ██║██║   ██║
██║     ██╔══██║╚════██║██║██║╚██╗██║██║   ██║
╚██████╗██║  ██║███████║██║██║ ╚████║╚██████╔╝
 ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝
"""+RESET)

    print(CYAN+"        TOOL PHÂN TÍCH CASINO AI\n"+RESET)

# ===== PHÂN TÍCH =====
def phan_tich(num):

    digits=[int(i) for i in num]

    tong=sum(digits)

    dau=digits[0]
    cuoi=digits[-1]

    taixiu="TÀI" if dau>=5 else "XỈU"
    chanle="CHẴN" if dau%2==0 else "LẺ"

    hopchat="CHẤT" if dau in [1,2,3,5,7] else "HỢP"

    if dau>cuoi:
        rongho="RỒNG"
    elif dau<cuoi:
        rongho="HỔ"
    else:
        rongho="HÒA"

    return tong,taixiu,chanle,hopchat,rongho

# ===== COLOR =====
def color_tx(x):
    return RED+x+RESET if x=="TÀI" else BLUE+x+RESET

def color_cl(x):
    return GREEN+x+RESET if x=="CHẴN" else MAGENTA+x+RESET

def color_hc(x):
    return MAGENTA+x+RESET if x=="HỢP" else YELLOW+x+RESET

def color_rh(x):

    if x=="RỒNG":
        return GREEN+x+RESET

    if x=="HỔ":
        return RED+x+RESET

    return YELLOW+x+RESET

# ===== BẢNG =====
def draw_table():

    print(CYAN+"┌────┬────────┬──────┬────────┬────────┬──────────┬────────┐"+RESET)
    print(CYAN+"│STT │KẾT QUẢ │ TỔNG │TÀI/XỈU │CHẴN/LẺ │HỢP/CHẤT │RỒNG/HỔ │"+RESET)
    print(CYAN+"├────┼────────┼──────┼────────┼────────┼──────────┼────────┤"+RESET)

    for idx,i in enumerate(history,start=1):

        highlight=YELLOW if idx==len(history) else WHITE

        stt=f"{highlight}{idx:<3}{RESET}"
        kq=f"{i[0]:<6}"
        tong=f"{i[1]:<4}"

        tx=color_tx(i[2])
        cl=color_cl(i[3])
        hc=color_hc(i[4])
        rh=color_rh(i[5])

        print(f"│{stt} │ {kq} │ {tong} │ {tx:<6}    │ {cl:<6}     │ {hc:<8}     │ {rh:<6}    │")

    print(CYAN+"└────┴────────┴──────┴────────┴────────┴──────────┴────────┘"+RESET)

# ===== XU HƯỚNG =====
def xu_huong():

    if len(history)<5:
        return

    print(YELLOW+"\n===== GỢI Ý XU HƯỚNG ====="+RESET)

    def trend(data,name,color_func):

        last=data[-5:]
        most=max(set(last),key=last.count)

        print(f"{name} : {color_func(most)}")

    trend([i[2] for i in history],"TÀI/XỈU",color_tx)
    trend([i[3] for i in history],"CHẴN/LẺ",color_cl)
    trend([i[4] for i in history],"HỢP/CHẤT",color_hc)
    trend([i[5] for i in history],"RỒNG/HỔ",color_rh)

# ===== KIỂM TRA DỰ ĐOÁN =====
def check_prediction(tx,cl,hc,rh):

    global last_prediction

    if not last_prediction:
        return

    print(YELLOW+"\n===== KẾT QUẢ DỰ ĐOÁN ====="+RESET)

    def check(name,real,key,color_func):

        pred=last_prediction[key]

        if pred==real:
            stats[key][0]+=1
            result=GREEN+"✅ ĐÚNG"+RESET
        else:
            stats[key][1]+=1
            result=RED+"✘ SAI"+RESET

        total=stats[key][0]+stats[key][1]
        rate=(stats[key][0]/total)*100 if total else 0

        print(f"{name} : {color_func(pred)} {result} ({rate:.1f}%)")

    check("TÀI/XỈU",tx,"tx",color_tx)
    check("CHẴN/LẺ",cl,"cl",color_cl)
    check("HỢP/CHẤT",hc,"hc",color_hc)
    check("RỒNG/HỔ",rh,"rh",color_rh)

# ===== DỰ ĐOÁN =====
def du_doan():

    global last_prediction

    if len(history)<5:
        return

    print(CYAN+"\n===== DỰ ĐOÁN TIẾP THEO ====="+RESET)

    def predict(data):

        last3=data[-3:]
        last5=data[-5:]

        if last3.count(last3[0])==3:
            return last3[0]

        if data[-1]!=data[-2]:
            return data[-2]

        return max(set(last5),key=last5.count)

    tx=predict([i[2] for i in history])
    cl=predict([i[3] for i in history])
    hc=predict([i[4] for i in history])
    rh=predict([i[5] for i in history])

    last_prediction={
        "tx":tx,
        "cl":cl,
        "hc":hc,
        "rh":rh
    }

    print(f"TÀI/XỈU : {color_tx(tx)}")
    print(f"CHẴN/LẺ : {color_cl(cl)}")
    print(f"HỢP/CHẤT : {color_hc(hc)}")
    print(f"RỒNG/HỔ : {color_rh(rh)}")

# ===== AI PREDICT =====
def ai_predict(data):

    if len(data)<10:
        return None,0

    last10=data[-10:]

    count={}

    for i in last10:
        count[i]=count.get(i,0)+1

    pred=max(count,key=count.get)

    conf=(count[pred]/10)*100

    return pred,conf

# ===== AI DỰ ĐOÁN =====
def ai_du_doan():

    if len(history)<10:
        return

    print(MAGENTA+"\n===== AI DỰ ĐOÁN ====="+RESET)

    def show(data,name):

        pred,conf=ai_predict(data)

        if pred:
            color=GREEN if conf>=70 else YELLOW
            print(color+f"{name} : {pred} (AI {conf:.0f}%)"+RESET)

    show([i[2] for i in history],"TÀI/XỈU")
    show([i[3] for i in history],"CHẴN/LẺ")
    show([i[4] for i in history],"HỢP/CHẤT")
    show([i[5] for i in history],"RỒNG/HỔ")

# ===== MAIN =====
clear()
logo()

while True:

    cmd=input(WHITE+"\nNhập kết quả (5 số) | c=clear | q=thoát : "+RESET)

    if cmd.lower()=="q":
        break

    if cmd.lower()=="c":

        history.clear()
        clear()
        logo()
        continue

    if len(cmd)!=5 or not cmd.isdigit():

        print(RED+"Sai định dạng!"+RESET)
        continue

    tong,tx,cl,hc,rh=phan_tich(cmd)

    history.append((cmd,tong,tx,cl,hc,rh))

    clear()
    logo()

    draw_table()

    check_prediction(tx,cl,hc,rh)

    xu_huong()

    du_doan()

    ai_du_doan()