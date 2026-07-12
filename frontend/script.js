"use strict";

const API_URL = "/jobs";

const totalJobsElement = document.querySelector("#total-jobs");
const averageSalaryElement = document.querySelector("#average-salary");
const juniorJobsElement = document.querySelector("#junior-jobs");
const noGermanJobsElement = document.querySelector("#no-german-jobs");
const skillsListElement = document.querySelector("#skills-list");
const jobsContainerElement = document.querySelector("#jobs-container");
const emptyMessageElement = document.querySelector("#empty-message");
const apiStatusElement = document.querySelector("#api-status");

const searchInput = document.querySelector("#search-input");
const experienceFilter = document.querySelector("#experience-filter");
const remoteFilter = document.querySelector("#remote-filter");
const germanFilter = document.querySelector("#german-filter");

let allJobs = [];


function normalizeValue(value) {
    return String(value ?? "")
        .trim()
        .toLowerCase();
}


function formatCurrency(value, currency = "EUR") {
    if (value === null || value === undefined) {
        return "Salary not listed";
    }

    return new Intl.NumberFormat(
        "en-AT",
        {
            style: "currency",
            currency,
            maximumFractionDigits: 0,
        }
    ).format(value);
}


function calculateAverageSalary(job) {
    const minimum = job.salary_min;
    const maximum = job.salary_max;

    if (minimum === null && maximum === null) {
        return null;
    }

    if (minimum !== null && maximum !== null) {
        return (minimum + maximum) / 2;
    }

    return minimum ?? maximum;
}


function getSkillNames(job) {
    const skills = [
        ["Excel", job.excel_required],
        ["SQL", job.sql_required],
        ["Power BI", job.power_bi_required],
        ["Python", job.python_required],
        ["Jira", job.jira_required],
        ["SAP", job.sap_required],
    ];

    return skills
        .filter(([, required]) => required)
        .map(([name]) => name);
}


function renderStatistics(jobs) {
    totalJobsElement.textContent = jobs.length;

    const salaryValues = jobs
        .map(calculateAverageSalary)
        .filter((salary) => salary !== null);

    if (salaryValues.length > 0) {
        const salaryTotal = salaryValues.reduce(
            (total, salary) => total + salary,
            0
        );

        const averageSalary = salaryTotal / salaryValues.length;

        averageSalaryElement.textContent = formatCurrency(
            averageSalary,
            "EUR"
        );
    } else {
        averageSalaryElement.textContent = "Not available";
    }

    const juniorJobs = jobs.filter(
        (job) =>
            normalizeValue(job.experience_level) === "junior"
    );

    juniorJobsElement.textContent = juniorJobs.length;

    const noGermanJobs = jobs.filter(
        (job) => job.german_required === false
    );

    noGermanJobsElement.textContent = noGermanJobs.length;
}


function renderSkills(jobs) {
    const skills = {
        "Excel": 0,
        "SQL": 0,
        "Power BI": 0,
        "Python": 0,
        "Jira": 0,
        "SAP": 0,
    };

    jobs.forEach((job) => {
        if (job.excel_required) {
            skills.Excel += 1;
        }

        if (job.sql_required) {
            skills.SQL += 1;
        }

        if (job.power_bi_required) {
            skills["Power BI"] += 1;
        }

        if (job.python_required) {
            skills.Python += 1;
        }

        if (job.jira_required) {
            skills.Jira += 1;
        }

        if (job.sap_required) {
            skills.SAP += 1;
        }
    });

    const sortedSkills = Object.entries(skills).sort(
        ([, firstCount], [, secondCount]) =>
            secondCount - firstCount
    );

    skillsListElement.innerHTML = "";

    sortedSkills.forEach(([skill, count]) => {
        const percentage = jobs.length
            ? Math.round((count / jobs.length) * 100)
            : 0;

        const row = document.createElement("article");

        row.className = "skill-row";

        row.innerHTML = `
            <div class="skill-top">
                <span>${skill}</span>
                <span>${count} jobs · ${percentage}%</span>
            </div>

            <div class="skill-track">
                <div
                    class="skill-fill"
                    style="width: ${percentage}%"
                ></div>
            </div>
        `;

        skillsListElement.appendChild(row);
    });
}


function createJobCard(job) {
    const card = document.createElement("article");

    card.className = "job-card";

    const skillTags = getSkillNames(job);

    const skillsHtml = skillTags.length
        ? skillTags
            .map(
                (skill) =>
                    `<span class="skill-tag">${skill}</span>`
            )
            .join("")
        : `<span class="badge">No listed technical skills</span>`;

    const salaryAverage = calculateAverageSalary(job);

    const salaryText = salaryAverage === null
        ? "Salary not listed"
        : formatCurrency(
            salaryAverage,
            job.currency || "EUR"
        );

    const germanText = job.german_required === true
        ? "German required"
        : job.german_required === false
            ? "No German required"
            : "German requirement unknown";

    const collectedDate = job.date_collected
        ? new Date(job.date_collected).toLocaleDateString(
            "en-GB"
        )
        : "Unknown date";

    card.innerHTML = `
        <div class="job-card-header">
            <div>
                <h3>${job.job_title}</h3>
                <p class="company-name">
                    ${job.company} · ${job.city}
                </p>
            </div>

            <span class="job-id">
                #${job.id}
            </span>
        </div>

        <div class="job-meta">
            <span class="badge">
                ${job.experience_level || "Level unknown"}
            </span>

            <span class="badge">
                ${job.remote_type || "Work type unknown"}
            </span>

            <span class="badge">
                ${germanText}
            </span>
        </div>

        <div class="skills-tags">
            ${skillsHtml}
        </div>

        <p class="salary">
            ${salaryText}
        </p>

        <div class="job-card-footer">
            <span class="source">
                ${job.source} · ${collectedDate}
            </span>

            <a
                class="apply-link"
                href="${job.application_link}"
                target="_blank"
                rel="noopener noreferrer"
            >
                View Job
            </a>
        </div>
    `;

    return card;
}


function renderJobs(jobs) {
    jobsContainerElement.innerHTML = "";

    emptyMessageElement.classList.toggle(
        "hidden",
        jobs.length !== 0
    );

    jobs.forEach((job) => {
        jobsContainerElement.appendChild(
            createJobCard(job)
        );
    });
}


function filterJobs() {
    const searchValue = normalizeValue(searchInput.value);
    const experienceValue = normalizeValue(
        experienceFilter.value
    );
    const remoteValue = normalizeValue(
        remoteFilter.value
    );
    const germanValue = germanFilter.value;

    const filteredJobs = allJobs.filter((job) => {
        const searchableText = normalizeValue(
            `${job.job_title} ${job.company}`
        );

        const matchesSearch =
            searchableText.includes(searchValue);

        const matchesExperience =
            !experienceValue ||
            normalizeValue(job.experience_level) ===
                experienceValue;

        const matchesRemote =
            !remoteValue ||
            normalizeValue(job.remote_type) === remoteValue;

        const matchesGerman =
            !germanValue ||
            String(job.german_required) === germanValue;

        return (
            matchesSearch &&
            matchesExperience &&
            matchesRemote &&
            matchesGerman
        );
    });

    renderJobs(filteredJobs);
}


async function checkApiHealth() {
    try {
        const response = await fetch("/health");

        if (!response.ok) {
            throw new Error("Health check failed.");
        }

        apiStatusElement.textContent =
            "Backend connected and healthy";
    } catch (error) {
        apiStatusElement.textContent =
            "Backend connection failed";

        console.error(error);
    }
}


async function loadJobs() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error(
                `API request failed: ${response.status}`
            );
        }

        allJobs = await response.json();

        renderStatistics(allJobs);
        renderSkills(allJobs);
        renderJobs(allJobs);
    } catch (error) {
        jobsContainerElement.innerHTML = `
            <p class="empty-message">
                Job listings could not be loaded.
            </p>
        `;

        skillsListElement.innerHTML = `
            <p class="empty-message">
                Skill analysis could not be loaded.
            </p>
        `;

        console.error(error);
    }
}


[
    searchInput,
    experienceFilter,
    remoteFilter,
    germanFilter,
].forEach((element) => {
    element.addEventListener(
        "input",
        filterJobs
    );

    element.addEventListener(
        "change",
        filterJobs
    );
});


checkApiHealth();
loadJobs();