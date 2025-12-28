class Section:
    def __init__(self, name, y_start, y_end, skin_thickness, SparWeb_thickness, Spar_Area, Stringer_Area):
        self.name = name
        self.y_start = y_start
        self.y_end = y_end
        self.skin_thickness = skin_thickness
        self.SparWeb_thickness = SparWeb_thickness
        self.Spar_Area = Spar_Area
        self.Stringer_Area = Stringer_Area

class Wing:
    def __init__(self, span_length, chord_root, taper_ratio):
        self.span_length = span_length
        self.chord_root = chord_root
        self.taper_ratio = taper_ratio
        self.sections = []

    def calculate_chord(self):
        return self.chord_root * self.taper_ratio

    def add_section(self, section):
        self.sections.append(section)

    def determine_section_(self, y_position):
        if not (0 <= y_position <= self.span_length):
            raise ValueError("y_position must be within the span length of the wing.")
        for section in self.sections:
            if section.y_start <= y_position <= section.y_end:
                return section
        raise ValueError("No section found for the given y_position.")

class Stringer:
    def __init__(self, pos_chord, section):
        self.pos_chord = pos_chord
        self.area = section.Stringer_Area
        

if __name__ == "__main__":
    # Example usage

    #==1. Section Declaration Test==#
    SectionA = Section("SectionA", y_start=0.0, y_end=5.0, skin_thickness=0.01, SparWeb_thickness=0.005, Spar_Area=0.002, Stringer_Area=0.001)
    SectionB = Section("SectionB", y_start=5.0, y_end=10.0, skin_thickness=0.008, SparWeb_thickness=0.004, Spar_Area=0.0015, Stringer_Area=0.0008)
    wing = Wing(span_length=10.0, chord_root=3.0, taper_ratio=0.5)
    wing.add_section(SectionA)
    wing.add_section(SectionB)

    #==2. Cross-Check Section Properties==#
    span_y = 6.0
    current_section = wing.determine_section_(span_y)
    print(f"Section for y={span_y}: {current_section.name} (y_start={current_section.y_start}, y_end={current_section.y_end})")


    #==3. Stringer Declaration Test==#
    stringer_1 = Stringer(pos_chord=0.3, section=SectionA)
    print(f"Stringer at {stringer_1.pos_chord*100}% chord has area: {stringer_1.area} m^2")