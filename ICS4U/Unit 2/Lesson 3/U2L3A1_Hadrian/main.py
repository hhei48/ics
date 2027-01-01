from HockeyStick import HockeyStick

def main():
    # 4 HockeyStick instances
    bauer_vapor=HockeyStick(54, 35, 320)
    warrior_alpha=HockeyStick(length=55, flex=55, curve="W03", weight=375, kick_point="hybrid")
    ccm_tacks=HockeyStick(64, 75, 340, "P28", "mid")
    bauer_supreme=HockeyStick(58, 100, 450, kick_point="high")

    # 2 attribute change
    bauer_vapor.flex=40
    warrior_alpha.weight=360

    # 2 method access
    ccm_tacks.get_specs()
    bauer_supreme.slap_shot()

if __name__=="__main__":
    main()
