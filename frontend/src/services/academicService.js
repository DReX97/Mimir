//Handles API communication for courses, academic years and modules.

//Use the configured backend URL or fall back to local development.
const API_BASE_URL =
    import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";


//Reusable function for retrieving JSON data from the backend.
async function fetchData(endpoint, signal) {
    //The signal allows pending requests to be cancelled
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        signal
    });

    //Handle unsuccessful HTTP response
    if (!response.ok) {
        throw new Error(`Request failed: ${response.status}`);
    }

    return response.json();
}


//Retrieve available courses.
export function getCourses(signal) {
    return fetchData("/courses", signal);
}


//Retrieve academic years for a course.
export function getAcademicYears(courseId, signal) {
    return fetchData(`/courses/${courseId}/years`, signal);
}


//Retrieve modules for an academic year.
export function getModules(yearId, signal) {
    return fetchData(`/years/${yearId}/modules`, signal);
}


//Assemble the academic structure required for navigation.
export async function getAcademicStructure(signal) {
    const courses = await getCourses(signal);

    //prevent navigation from loading without an available course.
    if (courses.length === 0) {
        throw new Error("No courses available.");
    }

    const course = courses[0];
    const years = await getAcademicYears(course.id, signal);

    //retrieve module lists concurrently to reduce loading time.
    const yearsWithModules = await Promise.all(
        years.map(async (year) => ({
            ...year,
            modules: await getModules(year.id, signal)
        }))
    );

    return {
        course,
        years: yearsWithModules
    };
}