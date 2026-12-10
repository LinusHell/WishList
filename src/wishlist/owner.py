from dataclasses import dataclass, field

@dataclass(eq=False)
class owner():
    name: str
    age: int | None = None
    sizes: dict[str,str] = field(default_factory=dict)
    signature_colors: list[str] = field(default_factory=list)
    hated_colors: list[str] = field(default_factory=list)