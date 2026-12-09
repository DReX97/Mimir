//Resuable navigation component for academic structure.
function AcademicNavigation({
    course,
    years,
    selectedYearId,
    selectedModuleId,
    onSelectCourse,
    onSelectYear,
    onSelectModule
}) {
    return (
        <nav className="academic-navigation"
             aria-label="Academic navigation">

            <h2>{course.name}</h2>

            {/*Navigate back to the shared course feed*/}
            <button
                type="button"
                className="course-button"
                onClick={onSelectCourse}
            >
                Shared Course Feed
            </button>

            <h3>Academic Years</h3>

            {/*Generate navigation from the retrieved academic years*/}
            {years.map((year) => (
                <div className="year-group" key={year.id}>

                    <button
                        type="button"
                        className="year-button"
                        aria-expanded={selectedYearId === year.id}
                        onClick={() => onSelectYear(year.id)}
                    >
                        Year {year.year_number}
                    </button>

                    {/*Display modules only for the selected years*/}
                    {selectedYearId === year.id && (
                        <div className="module-list">

                            {year.modules.map((module) => (
                                <button
                                    type="button"
                                    key={module.id}
                                    className={
                                        selectedModuleId === module.id
                                            ? "module-button active"
                                            : "module-button"
                                    }
                                    aria-pressed={
                                        selectedModuleId === module.id
                                    }
                                    onClick={() => onSelectModule(module.id)}
                                >
                                    {module.name}
                                </button>
                            ))}

                        </div>
                    )}

                </div>
            ))}

        </nav>
    );
}

export default AcademicNavigation;