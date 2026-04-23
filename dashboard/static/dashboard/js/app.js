// State
let timetableData = [];
let homeworkData = [];
let gradesData = [];

// DOM
const refreshBtn = document.getElementById('refreshBtn');
const timetableContainer = document.getElementById('timetableContainer');
const homeworkContainer = document.getElementById('homeworkContainer');
const gradesContainer = document.getElementById('gradesContainer');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorAlert = document.getElementById('errorAlert');
const errorMessage = document.getElementById('errorMessage');
const lastUpdatedSpan = document.getElementById('lastUpdated');

document.addEventListener('DOMContentLoaded', () => {
    refreshBtn.addEventListener('click', loadAllData);
    errorAlert.querySelector('.btn-close').addEventListener('click', hideError);
    loadAllData();
});

async function loadAllData() {
    showLoading(true);
    hideError();
    refreshBtn.disabled = true;

    try {
        await Promise.all([loadTimetable(), loadHomework(), loadGrades()]);
        updateTimestamp();
    } catch (err) {
        showError(err.message || 'Failed to load data');
    } finally {
        showLoading(false);
        refreshBtn.disabled = false;
    }
}

async function fetchSection(url, label) {
    const res = await fetch(url);
    const result = await res.json();
    if (result.status === 'error') {
        const msg = result.message || `Failed to fetch ${label}`;
        throw new Error(result.hint ? `${msg}\n\n${result.hint}` : msg);
    }
    return result.data;
}

async function loadTimetable() {
    try {
        timetableData = await fetchSection('/api/timetable/', 'timetable');
        renderTimetable();
    } catch (err) {
        throw new Error(`Schedule: ${err.message}`);
    }
}

async function loadHomework() {
    try {
        homeworkData = await fetchSection('/api/homework/', 'homework');
        renderHomework();
    } catch (err) {
        throw new Error(`Homework: ${err.message}`);
    }
}

async function loadGrades() {
    try {
        gradesData = await fetchSection('/api/grades/', 'grades');
        renderGrades();
    } catch (err) {
        throw new Error(`Grades: ${err.message}`);
    }
}

function renderTimetable() {
    if (!timetableData?.length) {
        timetableContainer.innerHTML = '<p class="placeholder">No schedule available</p>';
        return;
    }

    const daySelector = document.createElement('div');
    daySelector.className = 'day-selector';

    const schedules = [];

    timetableData.forEach((day, i) => {
        const date = new Date(day.date);
        const btn = document.createElement('button');
        btn.className = `day-btn${i === 0 ? ' active' : ''}`;
        btn.dataset.index = i;
        btn.innerHTML = `
            <span class="day-name">${day.day_name.substring(0, 3)}</span>
            <span class="day-num">${date.getDate()}</span>
        `;
        btn.addEventListener('click', () => selectDay(i));
        daySelector.appendChild(btn);

        const schedule = document.createElement('div');
        schedule.className = `day-schedule${i !== 0 ? ' hidden' : ''}`;
        schedule.dataset.index = i;

        if (day.lessons?.length) {
            day.lessons.forEach(lesson => {
                schedule.innerHTML += `
                    <div class="lesson">
                        <div class="lesson-period-badge">${lesson.period}</div>
                        <div class="lesson-info">
                            <div class="lesson-subject">${escapeHtml(lesson.subject)}</div>
                            <div class="lesson-meta">
                                <span class="lesson-meta-item">${escapeHtml(lesson.teacher)}</span>
                                <span class="lesson-meta-item">${escapeHtml(lesson.classroom)}</span>
                            </div>
                        </div>
                        ${lesson.start_time ? `<div class="lesson-time">${lesson.start_time}</div>` : ''}
                    </div>
                `;
            });
        } else {
            schedule.innerHTML = '<p class="placeholder">No lessons</p>';
        }

        schedules.push(schedule);
    });

    timetableContainer.innerHTML = '';
    timetableContainer.appendChild(daySelector);
    schedules.forEach(s => timetableContainer.appendChild(s));
}

function selectDay(index) {
    document.querySelectorAll('.day-btn').forEach((btn, i) => {
        btn.classList.toggle('active', i === index);
    });
    document.querySelectorAll('.day-schedule').forEach((el, i) => {
        el.classList.toggle('hidden', i !== index);
    });
}

function renderHomework() {
    if (!homeworkData?.length) {
        homeworkContainer.innerHTML = '<p class="placeholder">No homework assigned</p>';
        return;
    }

    homeworkContainer.innerHTML = homeworkData.map(hw => `
        <div class="homework-item">
            <div class="homework-title">${escapeHtml(hw.title)}</div>
            <div class="homework-due">${formatDate(hw.due_date)}</div>
        </div>
    `).join('');
}

function renderGrades() {
    if (!gradesData?.length) {
        gradesContainer.innerHTML = '<p class="placeholder">No grades available</p>';
        return;
    }

    gradesContainer.innerHTML = gradesData.map(group => `
        <div class="subject-group">
            <div class="subject-name">${escapeHtml(group.subject)}</div>
            ${(group.grades || []).map(grade => `
                <div class="grade-item">
                    <span class="grade-title">${escapeHtml(grade.title)}</span>
                    <span class="grade-value">${escapeHtml(grade.value)}</span>
                </div>
            `).join('')}
        </div>
    `).join('');
}

function formatDate(dateStr) {
    try {
        return new Date(dateStr + 'T00:00:00').toLocaleDateString('en-US', {
            weekday: 'short', month: 'short', day: 'numeric'
        });
    } catch {
        return dateStr;
    }
}

function escapeHtml(text) {
    const d = document.createElement('div');
    d.textContent = text || '';
    return d.innerHTML;
}

function showLoading(show) {
    loadingSpinner.classList.toggle('hidden', !show);
}

function showError(message) {
    errorMessage.innerHTML = message.split('\n').map(l => escapeHtml(l)).join('<br>');
    errorAlert.classList.remove('hidden');
}

function hideError() {
    errorAlert.classList.add('hidden');
}

function updateTimestamp() {
    const now = new Date();
    lastUpdatedSpan.textContent = now.toLocaleTimeString('en-US', {
        hour: 'numeric', minute: '2-digit'
    });
}