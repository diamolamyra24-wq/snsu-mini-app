import { Component } from '@angular/core';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { Router } from '@angular/router';
import { FormsModule } from '@angular/forms';
import {
  IonHeader,
  IonToolbar,
  IonContent,
  IonInput,
  IonItem,
  IonButton,
  IonTitle,
  IonCard,
  IonCardHeader,
  IonCardTitle,
  IonCardContent,
  IonLabel,
  IonText,
  IonIcon
} from '@ionic/angular/standalone';

// ✅ Import Ionicons for use in the app
import { addIcons } from 'ionicons';
import { lockClosedOutline, personOutline } from 'ionicons/icons';

addIcons({
  lockClosedOutline,
  personOutline
});

@Component({
  selector: 'app-signup',
  templateUrl: './signup.page.html',
  styleUrls: ['./signup.page.scss'],
  standalone: true,
  imports: [
    IonText,
    IonLabel,
    IonCardContent,
    IonCard,
    IonHeader,
    IonIcon,
    IonToolbar,
    IonTitle,
    IonContent,
    IonInput,
    IonItem,
    IonButton,
    FormsModule,
    HttpClientModule
  ]
})
export class SignupPage {
  full_name = '';
  email = '';
  password = '';

  constructor(
    private http: HttpClient,
    private router: Router
  ) {}

  signup() {
    const payload = {
      full_name: this.full_name,
      email: this.email,
      password: this.password
    };

    this.http.post('http://localhost:8080/snsu-sample/register.php', payload)
      .subscribe(
        (response: any) => {
          alert('✅ Registration Successful');
          this.router.navigate(['login']);
        },
        (error) => {
          console.error('❌ Registration Error:', error);
          alert('Registration Failed. Please try again.');
        }
      );
  }
}
