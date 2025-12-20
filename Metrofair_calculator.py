import wx

green_line = {
    1:"Madavara",2:"Chikkabidarakallu",3:"Manjunathanagar",4:"Nagasandra",
    5:"Dasarahalli",6:"Jalahalli",7:"Peenya Industry",8:"Peenya",
    9:"Goraguntepalya",10:"Yeshwanthpur",11:"Sandal Soap Factory",
    12:"Mahalakshmi",13:"Rajajinagar",14:"Kuvempu Road",15:"Srirampura",
    16:"Mantri Square Sampige Road",17:"Majestic",18:"Chickpete",
    19:"KR Market",20:"National College",21:"Lalbagh",
    22:"South End Circle",23:"Jayanagar",24:"RV Road",
    25:"Banashankari",26:"JP Nagar",27:"Yelachenahalli",    
    28:"Konanakunte Cross",29:"Doddakallasandra",
    30:"Vajarahalli",31:"Thalaghattapura",32:"Silk Institute"
}

yellow_line = {
    1:"RV Road",2:"Ragi Gudda",3:"Jayadeva Hospital",4:"BTM Layout",
    5:"Central Silk Board",6:"Bommanahalli",7:"Hongasandra",
    8:"Kudlu Gate",9:"Singasandra",10:"Hosa Road",
    11:"Beratena Agrahara",12:"Electronic City",
    13:"Infosys Foundation Konappana Agrahara",
    14:"Huskur Road",15:"Biocon Hebbagodi",16:"Bommasandra"
}


stations = []
station_map = {}

for k, v in green_line.items():
    name = f"{v} (Green Line)"
    stations.append(name)
    station_map[name] = ("Green", k) 

for k, v in yellow_line.items():
    name = f"{v} (Yellow Line)"
    stations.append(name)
    station_map[name] = ("Yellow", k)



def fare_cal(d):
    if 0 < d < 3: return "₹10"
    elif 2 < d < 5: return "₹20"
    elif 4 < d < 7: return "₹30"
    elif 6 < d < 9: return "₹40"
    elif 8 < d < 11: return "₹50"
    elif 10 < d < 16: return "₹60"
    elif 15 < d < 21: return "₹70"
    elif 20 < d < 26: return "₹80"
    else: return "₹90"



class MetroFareGUI(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Bangalore Metro Fare Calculator", size=(520, 360))
        panel = wx.Panel(self)

        vbox = wx.BoxSizer(wx.VERTICAL)

        title = wx.StaticText(panel, label="Bangalore Metro Fare Calculator")
        font = title.GetFont()
        font.PointSize += 4
        font = font.Bold()
        title.SetFont(font)

        vbox.Add(title, flag=wx.ALIGN_CENTER | wx.TOP, border=15)

        grid = wx.GridSizer(2, 2, 12, 12)

        self.source = wx.Choice(panel, choices=stations)
        self.dest = wx.Choice(panel, choices=stations)

        grid.Add(wx.StaticText(panel, label="Source Station"))
        grid.Add(self.source)
        grid.Add(wx.StaticText(panel, label="Destination Station"))
        grid.Add(self.dest)

        vbox.Add(grid, flag=wx.ALL | wx.CENTER, border=20)

        btn = wx.Button(panel, label="Calculate Fare")
        btn.Bind(wx.EVT_BUTTON, self.calculate)

        self.result = wx.StaticText(panel, label="", style=wx.ALIGN_CENTER)

        
        self.caution = wx.StaticText(panel, label="", style=wx.ALIGN_CENTER)
        self.caution.SetForegroundColour(wx.Colour(200, 0, 0)) 

        vbox.Add(btn, flag=wx.ALIGN_CENTER)
        vbox.Add(self.result, flag=wx.ALL | wx.ALIGN_CENTER, border=10)
        vbox.Add(self.caution, flag=wx.ALL | wx.ALIGN_CENTER, border=5)

        panel.SetSizer(vbox)
        self.Centre()
        self.Show()

    def calculate(self, event):
        if self.source.GetSelection() == wx.NOT_FOUND or self.dest.GetSelection() == wx.NOT_FOUND:
            wx.MessageBox("Please select both stations", "Error", wx.OK | wx.ICON_ERROR)
            return

        src_name = self.source.GetStringSelection()
        dst_name = self.dest.GetStringSelection()

        src_line, src_index = station_map[src_name]
        dst_line, dst_index = station_map[dst_name]

        
        if src_line == dst_line:
            distance = abs(src_index - dst_index)
            self.caution.SetLabel("")
        else:
           
            rv_green = 24
            rv_yellow = 1

            if src_line == "Green":
                distance = abs(src_index - rv_green) + abs(dst_index - rv_yellow)
            else:
                distance = abs(src_index - rv_yellow) + abs(dst_index - rv_green)

            self.caution.SetLabel("CAUTION: Interchange required at RV Road station.")

        fare = fare_cal(distance)
        self.result.SetLabel(f"Stations Travelled: {distance}\nFare: {fare}")


if __name__ == "__main__":
    app = wx.App()
    MetroFareGUI()
    app.MainLoop()

