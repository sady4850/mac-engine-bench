"""Colors shared by the charts. THEME picks one; css() gives the <style> body with light and dark modes."""
THEMES = {
    "teal": {
        "light": {"bg": "#ffffff", "t1": "#191919", "t2": "#6b6b6b", "rule": "#e6e6e6", "grid": "#efefef",
                  "bar": "#e3e3e3", "lead": "#009b8e", "second": "#a13d98", "none": "#8f8f8f", "on_lead": "#ffffff"},
        "dark": {"bg": "#171a1a", "t1": "#eef0ef", "t2": "#9aa09e", "rule": "#2e3332", "grid": "#262a29",
                 "bar": "#353a39", "lead": "#1fbfae", "second": "#cf6cc4", "none": "#8a8a8a", "on_lead": "#0b1514"},
    },
    "violet": {
        "light": {"bg": "#ffffff", "t1": "#18171f", "t2": "#6a6875", "rule": "#e6e5ec", "grid": "#efeef4",
                  "bar": "#e4e3ea", "lead": "#5b45d6", "second": "#b97f00", "none": "#8f8f8f", "on_lead": "#ffffff"},
        "dark": {"bg": "#16151c", "t1": "#efeef5", "t2": "#9b99a8", "rule": "#2e2c38", "grid": "#25232e",
                 "bar": "#35333f", "lead": "#9283f2", "second": "#e0a21a", "none": "#8a8a8a", "on_lead": "#14121f"},
    },
    "green": {
        "light": {"bg": "#faf8f4", "t1": "#1c1a16", "t2": "#6f6a60", "rule": "#e8e3d9", "grid": "#efebe3",
                  "bar": "#e5e0d6", "lead": "#16924a", "second": "#c8327a", "none": "#8f8a80", "on_lead": "#ffffff"},
        "dark": {"bg": "#161615", "t1": "#f0eee8", "t2": "#a19d93", "rule": "#302e2a", "grid": "#262522",
                 "bar": "#383631", "lead": "#36c776", "second": "#e8609f", "none": "#8a867d", "on_lead": "#0c1a11"},
    },
}
THEME = "teal"
FONT = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'


def rules(c):
    return (f".bg{{fill:{c['bg']}}}.t1{{fill:{c['t1']}}}.t2{{fill:{c['t2']}}}.onlead{{fill:{c['on_lead']}}}"
            f".rule{{stroke:{c['rule']};stroke-width:2}}.grid{{stroke:{c['grid']};stroke-width:2}}"
            f".iso{{stroke:{c['t2']};stroke-opacity:.55;stroke-width:2;stroke-dasharray:6 8;fill:none}}"
            f".bar{{fill:{c['bar']}}}.lead,.block{{fill:{c['lead']}}}.mtp{{fill:{c['second']}}}"
            f".none{{fill:{c['bg']};stroke:{c['none']};stroke-width:4}}.ring{{stroke:{c['bg']};stroke-width:3}}"
            f".none.ring{{stroke:{c['none']};stroke-width:4}}.tick{{stroke:{c['t1']};stroke-width:2;fill:none}}"
            f".accent{{fill:{c['lead']}}}")


def css(theme=None):
    t = THEMES[theme or THEME]
    return ("\n" + rules(t["light"]) + f"\ntext{{font-family:{FONT}}}.num{{font-variant-numeric:tabular-nums}}\n"
            "@media (prefers-color-scheme:dark){" + rules(t["dark"]) + "}\n")
