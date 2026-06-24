from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Case , Police , StegoExpert , Case
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime

from .models import Citizen, Lawyer

# Create your views here.
def home(request):
    return render(request,'index.html')

# Citizen Registration
# -------------------------------
def citizen_register(request):

    if request.method == "POST":

        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        aadhaar_number = request.POST.get("aadhaar_number")
        address = request.POST.get("address")

        username = request.POST.get("username")
        password = request.POST.get("password")

        # Username already exists check
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("citizen_register")

        # Create User
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        # Create Citizen profile
        Citizen.objects.create(
            user=user,
            full_name=full_name,
            email=email,
            phone=phone,
            aadhaar_number=aadhaar_number,
            address=address
        )

        messages.success(request, "Citizen Registered Successfully")

        return redirect("log_in")

    return render(request, "citizen_register.html")


def police_register(request):

    if request.method == "POST":

        # 🔹 User fields
        username = request.POST.get("username")
        password = request.POST.get("password")

        # 🔹 Police fields
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        station_name = request.POST.get("station_name")
        station_code = request.POST.get("station_code")
        rank = request.POST.get("rank")
        badge_number = request.POST.get("badge_number")
        station_address = request.POST.get("station_address")

        id_proof = request.FILES.get("id_proof")

        # ⚠️ Validation (IMPORTANT)
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("police_register")

        if Police.objects.filter(badge_number=badge_number).exists():
            messages.error(request, "Badge number already exists")
            return redirect("police_register")

        # ✅ Create User
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        # ✅ Create Police Profile
        Police.objects.create(
            user=user,
            full_name=full_name,
            email=email,
            phone=phone,
            station_name=station_name,
            station_code=station_code,
            rank=rank,
            badge_number=badge_number,
            station_address=station_address,
            id_proof=id_proof
        )

        messages.success(request, "Police registered successfully!")
        return redirect("log_in")

    return render(request, "police_register.html")


def stegoexpert_register(request):

    if request.method == "POST":

        # Get form data
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        experience_years = request.POST.get("experience_years")

        username = request.POST.get("username")
        password = request.POST.get("password")

        # 🔴 Check if user already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("stegoexpert_register")

        # ✅ Create User
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # ✅ Create StegoExpert Profile
        StegoExpert.objects.create(
            user=user,
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            experience_years=experience_years
        )

        messages.success(request, "Registration Successful!")
        return redirect("log_in")   # redirect to login page

    return render(request, "stegoexpert_register.html")

# -------------------------------
# Lawyer Registration
# -------------------------------
def lawyer_register(request):

    if request.method == "POST":

        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

        specialization = request.POST.get("specialization")
        bar_council_id = request.POST.get("bar_council_id")
        experience_years = request.POST.get("experience_years")
        office_address = request.POST.get("office_address")

        username = request.POST.get("username")
        password = request.POST.get("password")

        # Username check
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("lawyer_register")

        # Create user
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        # Create Lawyer profile
        Lawyer.objects.create(
            user=user,
            full_name=full_name,
            email=email,
            phone=phone,
            specialization=specialization,
            bar_council_id=bar_council_id,
            experience_years=experience_years,
            office_address=office_address
        )

        messages.success(request, "Lawyer Registered Successfully")

        return redirect("log_in")

    return render(request, "lawyer_register.html")

# LOGIN VIEW
# -------------------------
def log_in(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        # ================= SUPER ADMIN (JURY LOGIN) =================
        if username == "Superadmin@gmail.com" and password == "Superadmin@123":
            request.session['is_jury'] = True
            messages.success(request, "Jury Login Successful")
            return redirect("jury_dashboard")

        # ================= NORMAL LOGIN =================
        user = authenticate(username=username, password=password)

        if user is not None:

            login(request, user)

            # ✅ ADD MESSAGE HERE
            messages.success(request, "Login Successful")

            if user.is_superuser:
                return redirect("admin_dashboard")

            if Citizen.objects.filter(user=user).exists():
                return redirect("citizen_dashboard")

            if Lawyer.objects.filter(user=user).exists():
                return redirect("lawyer_dashboard")

            if Police.objects.filter(user=user).exists():
                return redirect("police_dashboard")

            if StegoExpert.objects.filter(user=user).exists():
                return redirect("stegoexpert_dashboard")

            return redirect("log_in")

        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, "login.html")

def log_out(request):

    logout(request)

    messages.success(request, "Logout Successful")

    return redirect("/")


@login_required
def citizen_dashboard(request):

    return render(request,"citizen_dashboard.html")


@login_required
def citizen_profile(request):

    citizen = Citizen.objects.get(user=request.user)

    return render(request, "citizen_profile.html", {"citizen": citizen})

import json

@login_required
def citizen_case_list(request):

    cases = Case.objects.select_related('lawyer')\
        .exclude(ai_result__isnull=True)\
        .exclude(ai_result="")\
        .order_by('-created_at')

    # ✅ FIX jury_options formatting
    for case in cases:
        if case.jury_options:
            try:
                # If stored as JSON list
                parsed = json.loads(case.jury_options)

                if isinstance(parsed, list):
                    case.jury_options = ", ".join(parsed)
                else:
                    case.jury_options = str(parsed)

            except:
                # If already normal string (comma separated)
                case.jury_options = case.jury_options.replace(",", ", ")

        else:
            case.jury_options = "Not Given"

    return render(request, "citizen_case_list.html", {
        "cases": cases
    })

@login_required
def police_dashboard(request):

    return render(request,"police_dashboard.html")

@login_required
def police_profile(request):

    police = Police.objects.get(user=request.user)

    return render(request, "police_profile.html", {
        "police": police
    })

@login_required
def created_cases(request):

    if request.method == "POST":

        case_title = request.POST.get("case_title")
        case_type = request.POST.get("case_type")
        accused_name = request.POST.get("accused_name")
        victim_name = request.POST.get("victim_name")
        description = request.POST.get("description")
        case_date = request.POST.get("case_date")

        evidence_file = request.FILES.get("evidence_file")
        evidence_name = request.POST.get("evidence_name")

        Case.objects.create(
            case_title=case_title,
            case_type=case_type,
            accused_name=accused_name,
            victim_name=victim_name,
            description=description,
            case_date=case_date,
            evidence_file=evidence_file,
            evidence_name=evidence_name
        )

        # ✅ ADD THIS LINE
        messages.success(request, "Case Created Successfully!")

        # ✅ VERY IMPORTANT (redirect to show message properly)
        return redirect("created_cases")

    cases = Case.objects.all().order_by('-created_at')

    return render(request, "created_cases.html", {
        "cases": cases
    })

@login_required
def case_history(request):

    cases = Case.objects.all().order_by('-created_at')

    return render(request, "case_history.html", {
        "cases": cases
    })



@login_required
def lawyer_dashboard(request):

    return render(request,"lawyer_dashboard.html")



@login_required
def lawyer_profile(request):

    lawyer = Lawyer.objects.get(user=request.user)

    return render(request,"lawyer_profile.html",{"lawyer":lawyer})

@login_required
def lawyer_available_cases(request):

    cases = Case.objects.all().order_by('-created_at')

    return render(request, "lawyer_available_cases.html", {
        "cases": cases
    })


@login_required
def lawyer_edit_case(request, case_id):

    case = get_object_or_404(Case, id=case_id)

    if request.method == "POST":
        # ================= BASIC INFO =================
        case.case_title = request.POST.get("case_title")
        case.case_type = request.POST.get("case_type")
        case.accused_name = request.POST.get("accused_name")
        case.victim_name = request.POST.get("victim_name")
        case.description = request.POST.get("description")

        # ================= DATE =================
        case_date = request.POST.get("case_date")
        if case_date:
            try:
                case.case_date = datetime.strptime(case_date, "%Y-%m-%d").date()
            except:
                messages.error(request, "Invalid date format")

        # ================= EVIDENCE 1 =================
        case.evidence_name = request.POST.get("evidence_name")

        if request.FILES.get("evidence_file"):
            case.evidence_file = request.FILES.get("evidence_file")

        # ================= EVIDENCE 2 (NEW LOGIC) =================
        case.evidence_name_2 = request.POST.get("evidence_name_2")

        if request.FILES.get("evidence_file_2"):
            case.evidence_file_2 = request.FILES.get("evidence_file_2")

        # ================= SAVE =================
        case.save()

        messages.success(request, "Case updated successfully!")

        return redirect("lawyer_case_history")

    return render(request, "lawyer_edit_case.html", {
        "case": case
    })

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.conf import settings
from .models import Case

import google.generativeai as genai


@login_required
def lawyer_case_form(request):

    if request.method == "POST":

        case_title = request.POST.get("case_title")
        case_type = request.POST.get("case_type")
        accused_name = request.POST.get("accused_name")
        victim_name = request.POST.get("victim_name")
        description = request.POST.get("description")
        case_date = request.POST.get("case_date")

        try:
            # ✅ Configure API key (NEW METHOD)
            genai.configure(api_key=settings.GEMINI_API_KEY)

            # ✅ Use Gemini 2.5 Flash
            model = genai.GenerativeModel("gemini-2.5-flash")

            # ✅ Prompt
            prompt = f"""
You are a professional Indian legal assistant.

Analyze the case below and give ONLY SHORT and IMPORTANT output.

Case:
Title: {case_title}
Type: {case_type}
Accused: {accused_name}
Victim: {victim_name}
Description: {description}

Give output in this STRICT FORMAT:

Explanation:
(2-3 lines only)

IPC Sections:
(list only section numbers with short meaning)

Legal Opinion:
(2-3 lines max)

Evidence Needed:
(only 3-4 bullet points)
"""

            # ✅ Generate response
            response = model.generate_content(prompt)

            # ✅ Safe text extraction
            ai_result = response.text if hasattr(response, "text") else str(response)

        except Exception as e:
            ai_result = f"AI Error: {str(e)}"

        # ✅ Save to DB
        Case.objects.create(
            lawyer=request.user,
            case_title=case_title,
            case_type=case_type,
            accused_name=accused_name,
            victim_name=victim_name,
            description=description,
            case_date=case_date,
            ai_result=ai_result
        )

        return render(request, "case_result.html", {
            "result": ai_result
        })

    return render(request, "lawyer_case_form.html")

@login_required
def lawyer_case_history(request):

    # ✅ Get all cases (latest updated first)
    cases = Case.objects.select_related('lawyer')\
        .all()\
        .order_by('-updated_at')

    # ✅ OPTIONAL: If you want only current lawyer cases, use this instead:
    # cases = Case.objects.filter(lawyer=request.user).order_by('-updated_at')

    return render(request, "lawyer_case_history.html", {
        "cases": cases
    })

# ================= DASHBOARD =================
@login_required
def stegoexpert_dashboard(request):

    total_cases = Case.objects.count()

    return render(request, "stegoexpert_dashboard.html", {
        "total_cases": total_cases
    })


# ================= PROFILE =================
@login_required
def stegoexpert_profile(request):

    expert = StegoExpert.objects.get(user=request.user)

    return render(request, "stegoexpert_profile.html", {
        "expert": expert
    })


# ================= ALL CASES =================
@login_required
def stegoexpert_all_cases(request):

    # ================= APPROVE / REJECT =================
    if request.method == "POST":

        case_id = request.POST.get("case_id")
        action = request.POST.get("action")  # approve / reject

        case = get_object_or_404(Case, id=case_id)

        if action == "approve":
            case.status = "Approved"

        elif action == "reject":
            case.status = "Pending"   # or create "Rejected" if you want

        case.save()

        messages.success(request, f"Case {action.capitalize()} Successfully")

        return redirect("stegoexpert_all_cases")

    # ================= GET CASES =================
    cases = Case.objects.all().order_by('-updated_at')

    return render(request, "stegoexpert_all_cases.html", {
        "cases": cases
    })

from datetime import datetime
from django.contrib import messages

@login_required
def stegoexpert_edit_case(request, case_id):

    case = get_object_or_404(Case, id=case_id)

    if request.method == "POST":

        case.case_title = request.POST.get("case_title")
        case.case_type = request.POST.get("case_type")
        case.accused_name = request.POST.get("accused_name")
        case.victim_name = request.POST.get("victim_name")
        case.description = request.POST.get("description")

        # ✅ JURY
        case.jury_options = request.POST.get("jury_options")

        # ================= DATE FIX =================
        case_date = request.POST.get("case_date")
        if case_date:
            try:
                case.case_date = datetime.strptime(case_date, "%Y-%m-%d").date()
            except:
                messages.error(request, "Invalid date format ❌")
                return redirect("stegoexpert_edit_case", case_id=case.id)

        # ================= EVIDENCE 1 =================
        case.evidence_name = request.POST.get("evidence_name")

        if request.FILES.get("evidence_file"):
            case.evidence_file = request.FILES.get("evidence_file")

        # ================= EVIDENCE 2 =================
        case.evidence_name_2 = request.POST.get("evidence_name_2")

        if request.FILES.get("evidence_file_2"):
            case.evidence_file_2 = request.FILES.get("evidence_file_2")

        # ================= SAVE =================
        case.save()

        # ✅ SUCCESS MESSAGE
        messages.success(request, "Case updated successfully! ✅")

        # 🔥 REDIRECT TO ALL CASES PAGE
        return redirect("stegoexpert_all_cases")

    return render(request, "stegoexpert_edit_case.html", {
        "case": case
    })

@login_required
def stegoexpert_case_history(request):

    cases = Case.objects.all().order_by('-updated_at')

    return render(request, "stegoexpert_case_history.html", {
        "cases": cases
    })

def jury_dashboard(request):

    if not request.session.get('is_jury'):
        return redirect("log_in")

    return render(request, "jury_dashboard.html")

def jury_profile(request):

    # 🔒 Security check (important)
    if not request.session.get('is_jury'):
        return redirect("log_in")

    # 👤 Static Jury Data
    jury_data = {
        "name": "Jury Admin",
        "email": "superadmin123@gmail.com",
        "role": "Jury Authority",
        "experience": "10+ Years",
        "access": "Full System Access"
    }

    return render(request, "jury_profile.html", {
        "jury": jury_data
    })

from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Case

def jury_all_cases(request):

    if not request.session.get('is_jury'):
        return redirect("log_in")

    cases = Case.objects.all().order_by('-updated_at')

    return render(request, "jury_all_cases.html", {
        "cases": cases
    })


def jury_ai_decision(request, case_id):

    case = get_object_or_404(Case, id=case_id)

    # 🔒 Only allow if approved
    if case.status != "Approved":
        messages.error(request, "⚠️ First approve the case")
        return redirect("jury_all_cases")

    try:
        # ✅ Configure Gemini
        genai.configure(api_key=settings.GEMINI_API_KEY)

        model = genai.GenerativeModel("gemini-2.5-flash")

        # ✅ AUTO DATA FROM CASE
        prompt = f"""
You are a professional Indian legal assistant and judge.

Analyze the case and give FINAL JUDGEMENT.

Case:
Title: {case.case_title}
Type: {case.case_type}
Accused: {case.accused_name}
Victim: {case.victim_name}
Description: {case.description}

Give output in this STRICT FORMAT:

Explanation:
(2-3 lines only)

IPC Sections:
(list only section numbers with short meaning)

Legal Opinion:
(2-3 lines max)

Evidence Needed:
(3-4 bullet points)

Final Decision:
(Who is guilty and why - very short)
"""

        response = model.generate_content(prompt)

        ai_result = response.text if hasattr(response, "text") else str(response)

        # ✅ SAVE RESULT IN DB
        case.ai_result = ai_result
        case.save()

    except Exception as e:
        ai_result = f"AI Error: {str(e)}"

    # ✅ SHOW RESULT PAGE
    return render(request, "jury_ai_result.html", {
        "case": case,
        "result": ai_result
    })

def jury_completed_cases(request):

    if not request.session.get('is_jury'):
        return redirect("log_in")

    # ✅ Only cases which have AI result
    cases = Case.objects.filter(
        status="Approved"
    ).exclude(ai_result__isnull=True).exclude(ai_result="")

    return render(request, "jury_completed_cases.html", {
        "cases": cases
    })