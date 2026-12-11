//Handles API communication for courses, academic years and modules.


import { apiRequest } from "./apiClient";


// Retrieve data using the shared API client.
function fetchData(endpoint, signal) {
    return apiRequest(endpoint, { signal });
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
