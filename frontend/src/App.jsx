import { useEffect, useState } from "react";

import AcademicNavigation from "./components/AcademicNavigation";
import PostForm from "./components/PostForm";
import PostFeed from "./components/PostFeed";
import { createPost } from "./services/postService";
import { getAcademicStructure } from "./services/academicService";

import "./App.css";

//Root component responsible for application state and layout.
function App() {
    //store academic data retrieved from the backend.
    const [academicData, setAcademicData] = useState(null);

    //track the selected academic year and module
    const [selectedYearId, setSelectedYearId] = useState(null);
    const [selectedModuleId, setSelectedModuleId] = useState(null);

    //tracks changes that require the discussion feed to reload.
    const [feedVersion, setFeedVersion] = useState(0);

    //store API error messages.
    const [error, setError] = useState("");

    //Retrieve academic data when the application loads.
    useEffect(() => {
        const controller = new AbortController();

        async function loadAcademicData() {
            try {
                const data = await getAcademicStructure(
                    controller.signal
                );

                //ignore results if the request has been cancelled.
                if (!controller.signal.aborted) {
                    setAcademicData(data);
                }
            } catch (error) {
                if (!controller.signal.aborted) {
                    setError(error.message);
                }
            }
        }

        loadAcademicData();

        //cancel pending requests when the effect is cleaned up
        return () => controller.abort();
    }, []);


    //Handle academic year selection.
    function handleYearSelect(yearId) {
        setSelectedYearId(
            currentId => currentId === yearId ? null : yearId
        );

        setSelectedModuleId(null);
    }


    //Reset navigation to the shared course feed.
    function handleCourseSelect() {
        setSelectedYearId(null);
        setSelectedModuleId(null);
    }

    // Create a post and refresh the discussion feed.
    async function handleCreatePost(postData) {
        await createPost(postData);

        setFeedVersion(
            currentVersion => currentVersion + 1
        );
    }


    //Display an error if academic data cannot be retrieved.
    if (error) {
        return (
            <p role="alert" className="status-message">
                Unable to load academic data: {error}
            </p>
        );
    }


    //Display a loading message until academic data is available.
    if (!academicData) {
        return (
            <p className="status-message">
                Loading academic information...
            </p>
        );
    }


    //Find the currently selected academic year.
    const selectedYear = academicData.years.find(
        year => year.id === selectedYearId
    );


    //Find the currently selected module.
    const selectedModule = selectedYear?.modules.find(
        module => module.id === selectedModuleId
    );

    //compose the main app layout
    return (
        <div className="app">

            <header className="app-header">
                <h1>Mimir</h1>
                <p>Student Community Platform</p>
            </header>

            <div className="app-layout">

                <AcademicNavigation
                    course={academicData.course}
                    years={academicData.years}
                    selectedYearId={selectedYearId}
                    selectedModuleId={selectedModuleId}
                    onSelectCourse={handleCourseSelect}
                    onSelectYear={handleYearSelect}
                    onSelectModule={setSelectedModuleId}
                />

                <main className="main-content">

                    <h2>
                        {selectedModule
                            ? selectedModule.name
                            : "Shared Course Feed"}
                    </h2>

                    <p>
                        {selectedModule
                            ? `Year ${selectedYear.year_number}`
                            : academicData.course.name}
                    </p>

                    <PostForm
                        key={selectedModuleId ?? "course"}
                        years={academicData.years}
                        selectedModuleId={selectedModuleId}
                        onCreate={handleCreatePost}
                    />

                    <PostFeed
                        key={`${selectedModuleId ?? "course"}-${feedVersion}`}
                        courseId={academicData.course.id}
                        moduleId={selectedModuleId}
                        modules={academicData.years.flatMap(
                            year => year.modules
                        )}
                    />

                </main>

            </div>

        </div>
    );
}

export default App;
