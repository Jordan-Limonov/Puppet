label menu:
    python:
        match dayState:
            case 1:
                menuText = "Your campaign has begun"
                jumpText = "battle1"
            case 2:
                menuText = ""
                jumpText = "battle2"
            case 3:
                menuText = ""
                jumpText = "battle3"
            case 4:
                menuText = ""
                jumpText = "battle4"
            case 5:
                menuText = ""
                jumpText = "battle5"
            case 6:
                menuText = ""
                jumpText = "battle6"
            case 7:
                menuText = ""
                jumpText = "battle7"
            case 8:
                menuText = ""
                jumpText = "battle8"
            case 9:
                menuText = ""
                jumpText = "battle9"
            case 10:
                menuText = ""
                jumpText = "battle10"
            case 11:
                menuText = ""
                jumpText = "battle11"
            case 12:
                menuText = ""
                jumpText = "battle12"
            case 13:
                menuText = ""
                jumpText = "battle13"
            case 14:
                menuText = ""
                jumpText = "battle14"
            case 15:
                menuText = ""
                jumpText = "battle15"
            case _:
                menuText = "ERROR"
    call screen day_menu(menuText, nextDay=Jump(jumpText))
    jump menu