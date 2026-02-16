def setup():
    size(1000,800)
    #welcome page
    global bg,playButton, setting,stageNum,instructionText
    global crossimg,treasureimg
    
    #gameplay
    global inbg,childimg,heartimg,direction
    global d,childX,childY,heart
    global treasure1Visible,treasure2Visible,treasure3Visible,treasure4Visible,treasure5Visible,treasure6Visible
    
    #gameplay2
    global dAndcBg,totalNum,img,x,a,basketImg,score,bombImg,timeIsUp,basketY,startTimes
    global rectX,rectY,rectW,rectH,rectA,rectB,rectC,rectD
    global imgW,imgH,dy,visible,type,usefulNum,uselessNum
    global randomNum
    
    bg=loadImage("cave1.jpg")
    playButton=loadImage("play.png")
    setting=loadImage("gear.png")
    crossimg=loadImage("cross.png")
    treasureimg=loadImage("treasure.png")
    
    inbg=loadImage("inside.jpg")
    childimg=loadImage("child.png")
    
    dAndcBg=loadImage("cave.jpg")
    basketImg=loadImage("basket.png")
    bombImg=loadImage("bomb.png")
    basketY=700
    
    childX=200
    childY=520
    d=80
    direction=0
    heart=3
    
    treasure1Visible=True
    treasure2Visible=True
    treasure3Visible=True
    treasure4Visible=True
    treasure5Visible=True
    treasure6Visible=True
        
    stageNum = 0 
    instructionText=False
    
    rectX = 370     #gameover button
    rectY = 430
    rectW = 255
    rectH = 80
    
    rectA = 370     #gameover button
    rectB = 430
    rectC = 255
    rectD = 80
    
    imgW=90
    imgH=70
    totalNum=27
    usefulNum=4
    uselessNum=3
    type=[]
    img=[]
    x=[]
    a=[]
    dy=[]
    visible=[]
    randomNum=0
    
    for i in range(3):
        for j in range(usefulNum):
            img.append(loadImage("useful"+str(j+1)+".png"))
            type.append(0)
            
        for k in range(uselessNum):
            img.append(loadImage("useless"+str(k+1)+".png"))
            type.append(1)
            
        for q in range(2):     
            img.append(loadImage("bomb.png"))
            type.append(2)
        
        
    for i in range(totalNum):
        x.append(random(180,width-imgW))
        a.append(-random(0,height))
        dy.append(random(3,8))
        visible.append(True)

    score=0
    heart=3

    timeIsUp=False
    startTime=millis()
    
    
def draw():
    global instructionText
    global heart,stageNum
    global treasure1Visible,treasure2Visible,treasure3Visible,treasure4Visible,treasure5Visible,treasure6Visible
    global childX,childY, startTime
    
    
    if (stageNum == 0):    # (stageNum == 0)
        startTime=millis()
        drawWelcome()
        if instructionText==True:    #instruction
            background(0)
            textSize(30)
            fill(255,255,255)
            text("In this game, you are the adventurer and you get lost in a cave...", 4,40)
            fill(255,0,0)
            text("You need to arrive the [EXIT] in the map to leave the cave, but there are", 4,90)
            text("some challenges you may confront!", 4,130)
            image(crossimg, 4,170,60,60)
            fill(255,255,255)
            textSize(22)
            text("= play [Drop And Catch], only catch useful items that can help you survive in the cave",70,210)
            image(treasureimg,4,250, 60,60)
            text("= random HP +1/0/-1 and you can choose not to pick up",80,290)
            textSize(30)
            fill(25,189,255)
            text(" In this game, you have a total of 3 HP. If HP=0, you lose the game", 4, 350)
            text(" If you arrive [EXIT],you win the game", 4,400)
            textSize(22)
            fill(255,255,255)
            text(" In [Drop And Catch], you are required to use the mouse to click the useful items in 30s...", 4,470)
            textSize(24)
            text(" 1. If you click one useful item, score + 1",4,520)
            text(" 2. If you click one useless item, score - 1",4,620)
            text(" 3. If you click one bomb , HP - 1 ",4,670)
            fill(255,0,0)
            text(" When score=15, you can keep going to the [EXIT]", 20,570)
            text(" When score < 0, you lose the game",20,720)
            textSize(30)
            text("Press i or I leave this page", 4, 770)
            if instructionText==False:
                drawWelcome()
                
    elif (stageNum == 1):
        startTime=millis()
        
        drawGamePlay()
        
        if heart==0:
            drawGameOver()
            
        elif heart>3:
            heart=3
        
        elif childX==760 and childY==200:
            drawGameFinally()
            stageNum=0
            setup()
            
        else:
                
            for y in range (200,600,80):
                for i in range (200,800,80):
                    fill(85,63,45)
                    rect(i,y,80,80)
                    
                    if treasure1Visible==True:
                        image(treasureimg,520,520,d,d)
                    elif treasure2Visible==True:
                        image(treasureimg,440,440,d,d)
                    elif treasure3Visible==True:
                        image(treasureimg,200,280,d,d)
                    elif treasure4Visible==True:
                        image(treasureimg,440,280,d,d)
                    elif treasure5Visible==True:
                        image(treasureimg,760,440,d,d)
                    elif treasure6Visible==True:
                        image(treasureimg,600,360,d,d)
                    
                        
                    if (childX==520 and childY==520):
                        treasure1Visible=False
                        
                    if (childX==440 and childY==440):
                        treasure2Visible=False
                        
                    if (childX==200 and childY==280):
                        treasure3Visible=False
                        
                    if (childX==440 and childY==280):
                        treasure4Visible=False
                        
                    if (childX==760 and childY==440):
                        treasure5Visible=False
                    
                    if (childX==600 and childY==360):
                        treasure6Visible=False
                    
                    
                # cross
                
                    if childX==280 and childY==520:         #1
                        image(crossimg,280,520,d,d)
                        stageNum =2
                    if childX==680 and childY==520:
                        image(crossimg,680,520,d,d)
                        stageNum = 2
                        
                    if childX==360 and childY==440:         #2
                        image(crossimg,360,440,d,d)
                        stageNum = 2
                    if childX==600 and childY==440:
                        image(crossimg,600,440,d,d)
                        stageNum = 2
                        
                    if childX==280 and childY==360:         #3
                        image(crossimg,280,360,d,d)
                        stageNum = 2
                        
                        
                    if childX==600 and childY==280:
                        image(crossimg,600,280,d,d)
                        stageNum = 2
                        
                    if childX==360 and childY==200:         #5
                        image(crossimg,360,200,d,d)
                        stageNum = 2
                    if childX==520 and childY==200:
                        image(crossimg,520,200,d,d)
                        stageNum = 2
                        
        image(childimg,childX,childY,80,80)
    
        
        
    elif (stageNum == 2):
        global timeIsUp,basketY,stageNum
        global startTime
        
        drawGamePlay2()
        
        if score>=15:  
            drawGameWin()
       
            
        elif timeIsUp==True:             #Lose
            drawGameOver()
            
        elif heart==0:
            drawGameOver()
            
        else:
                
            for i in range(totalNum):
                if visible[i]==True :
                    image(img[i],x[i],a[i],imgW,imgH)
                    a[i]=a[i]+dy[i]
                    
    
                    
                if a[i]>height and millis()-startTime>=6000:     #7s drop down
                        
                    x[i]=random(180,width-imgW)
                    a[i]= -random(0,height-imgH)
                    dy[i]=random(4,10)
                        
            if (millis()- startTime)/1000 ==30:
                timeIsUp=True
            
    
    
    elif (stageNum == 3):
        drawGameOver()
        
                
            
                        
            
    
    
        
def drawWelcome():
    image(bg,0,0,width,height)
    textSize(100)
    fill(255)
    text("Cave Of Mytery",150,200) #title
    fill(0)
    ellipse(475,460,250,100)
    textSize(70)
    fill(255)
    text("Play",410,480)          #play
    image(playButton,330,420,70,70)
    
    fill(0)
    ellipse(475,610,250,100)
    fill(255)
    textSize(46)
    text("Instruction",360,620)   #instruction
    image(setting,290,570,90,90)

def drawGamePlay():
    
    image(inbg,0,0,width,height) 
    image(treasureimg,600,5,d,d)
        
    textSize(40)
    fill(255)
    text("EXIT",760,190)   
    text("HP:"+str(heart),25,210)
    textSize(30)
    text("Random HP +1/0/-1",680, 50)

def drawGamePlay2():
    
    image(dAndcBg,0,0,width,height)    #background
    
    image(basketImg,mouseX-120/2,basketY-100/2,120,100)
    
    textSize(40)
    fill(0,0,255)
    text("Score:"+str(score),25,70)
    text("Time:" +str((millis()- startTime)/1000)+"s", 25,140)
    text("HP:"+str(heart),25,210)
    

def drawGameOver():
    image(dAndcBg,0,0,width,height)
    textSize(70)
    fill(50, 125, 168)
    text("Game Over!", 300,200 )
    textSize(50)
    text("Click the button once to restart", 200, 350)
    textSize(35)
    rect(rectX, rectY, rectW, rectH)
    fill(255,255,255)
    text("Welcome Page", 380,480)   

def drawGameWin():
    image(dAndcBg,0,0,width,height)
    textSize(100)
    fill(255,0,0)
    text("You Win!",300,250)
    textSize(30)
    text("Click the button get back to the map", 230, 350)
    textSize(35)
    rect(rectA, rectB, rectC, rectD)
    fill(255,255,255)
    text("Map page", 420,480)   
    
def drawGameFinally():
    textSize(50)
    fill(255,0,0)
    text("Arrive EXIT! You Win!",250,400)
    
    
    
def keyPressed():
    if (stageNum==0):
        keyPressed_welcome()
        
    elif (stageNum==1):
        keyPressed_gamePlay()
        
   
        
    
def keyPressed_welcome():
    global instructionText
    if key=="i" or key=="I" :
        instructionText=False

def keyPressed_gamePlay():
    global direction,childY,childX,heart
    global treasure1Visible,treasure2Visible,treasure3Visible,treasure4Visible,treasure5Visible,treasure6Visible
   
    if keyCode==UP or keyCode==DOWN or keyCode==LEFT  or keyCode==RIGHT:
        direction=keyCode
        if direction==UP:
            childY=childY-d
            
        elif direction==DOWN:
            childY=childY+d
            
        elif direction==LEFT:
            childX=childX-d
            
        elif direction==RIGHT:
            childX=childX+d
       
    if childX==520 and childY==520 and treasure1Visible==True:
        randomNum=random(0,100)
        if(randomNum<40):
            heart=heart-1
            
        elif randomNum>40 and randomNum<60:
            heart=heart+0
        else:
            heart=heart+1
            
    elif childX==440 and childY==440 and treasure2Visible==True:
        randomNum=random(0,100)
        if(randomNum<40):
            heart=heart-1
            
        elif randomNum>50 and randomNum<0:
            heart=heart+0
        else:
            heart=heart+1
        
    elif childX==200 and childY==280 and treasure3Visible==True:
        randomNum=random(0,100)
        if(randomNum<40):
            heart=heart-1
            
        elif randomNum>50 and randomNum<0:
            heart=heart+0
        else:
            heart=heart+1
    
    elif childX==440 and childY==280 and treasure4Visible==True:
        randomNum=random(0,100)
        if(randomNum<40):
            heart=heart-1
            
        elif randomNum>50 and randomNum<0:
            heart=heart+0
        else:
            heart=heart+1
    
    elif childX==760 and childY==440 and treasure5Visible==True:
        randomNum=random(0,100)
        if(randomNum<40):
            heart=heart-1
            
        elif randomNum>50 and randomNum<0:
            heart=heart+0
        else:
            heart=heart+1
    
    elif childX==600 and childY==360 and treasure6Visible==True:
        randomNum=random(0,100)
        if(randomNum<40):
            heart=heart-1
            
        elif randomNum>50 and randomNum<0:
            heart=heart+0
        else:
            heart=heart+1
    
    
def mousePressed():
    if stageNum==0:
        mousePressed_Welcome()
        
    if stageNum==2:
        mousePressed_GamePage2()
        
    if stageNum==1:
        mousePressed_GameOver()

    
        
def mousePressed_Welcome():
    global stageNum, instructionText
    if mouseX > 330 and mouseX < 410+70 and mouseY>420 and mouseY<420+70:
        stageNum=1

    elif mouseX > 290 and mouseX <290+250 and mouseY>570 and mouseY <570+100:
        instructionText=True
    
def mousePressed_GamePage2():
    global heart,score,visible
    global stageNum,childX,x,a,dy
    

    
    for i in range(totalNum):
        
        if x[i]< mouseX and x[i]+imgW>=mouseX and a[i]<basketY and a[i]+imgH >=basketY:
            
            if type[i]==0:
                score=score+1
                    
            elif type[i]==1:
                score=score-1
                
            elif type[i]==2:
                heart=heart-1
                score=score+0
                
            else:
                score=score+0
                
            x[i]=random(180,width-imgW)
            a[i]= -random(0,height-imgH)
            dy[i]=random(4,10)
        
    if (timeIsUp==True) : #Game Over
        if mouseX >= rectX and mouseX < rectX + rectW and \
           mouseY >= rectY and mouseY < rectY + rectH:
            stageNum=0
            setup()
            
    if  (heart==0):
        if mouseX >= rectX and mouseX < rectX + rectW and \
           mouseY >= rectY and mouseY < rectY + rectH:
            stageNum=0
            setup()
            
    if (score>=15):
        if mouseX >= rectA and mouseX < rectA + rectC and \
           mouseY >= rectB and mouseY < rectB + rectD:
            stageNum=1
            childX=childX+80
            score=0
            for i in range(totalNum):
                visible[i]=True
                
def mousePressed_GameOver():
    global stageNum,heart
    if  (heart==0):
        if mouseX >= rectX and mouseX < rectX + rectW and \
           mouseY >= rectY and mouseY < rectY + rectH:
            stageNum=0
            setup()
    
    
            
        
            
            


         
         
         



            
        
    
