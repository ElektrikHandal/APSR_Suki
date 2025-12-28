from Structure import StructuralElement, Stringer, Spar, WingBox
from Section import Section

if __name__ == "__main__":
    # Create a wing box and add structural elements

    

    wingbox = WingBox()
    wingbox.add_spar(Spar(chord_pct=0.25, area=0.005, name="Front Spar"))
    wingbox.add_spar(Spar(chord_pct=0.75, area=0.005, name="Rear Spar"))
    wingbox.add_stringer(Stringer(chord_pct=0.1, area=0.002, name="Stringer 1"))
    wingbox.add_stringer(Stringer(chord_pct=0.9, area=0.002, name="Stringer 2"))

    # Create a section of the wing
    section = Section(y_start=0.0, y_end=5.0, wingbox=wingbox, chord=2.0, name="Root Section")

    # Output total area of structural elements in the wing box
    total_area = section.wingbox.total_area()
    print(f"Total structural area in {section.name}: {total_area} m^2")