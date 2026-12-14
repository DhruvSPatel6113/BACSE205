from dataclasses import dataclass


@dataclass
class Subject:
    code: str
    name: str
    credits: int
    difficulty: int
    mastery: int
    days_to_exam: int


@dataclass
class CampusZone:
    name: str
    zone_type: str
    occupancy: int
    capacity: int
    temperature_c: float
    ambient_lux: int
    class_scheduled: bool
    devices_currently_on: bool = True


@dataclass
class PracticeQuestion:
    prompt: str
    options: list[str]
    correct_index: int
    hint: str
    explanation: str
